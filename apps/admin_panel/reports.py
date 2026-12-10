"""
Read-only aggregates for the admin dashboard.
"""
from datetime import datetime, time, timedelta
from decimal import Decimal

from django.db.models import Count, Q, Sum
from django.db.models.functions import TruncDate
from django.utils import timezone

from apps.customers.models import Customer
from apps.sales.models import Order

CHART_DAYS = 30

# Orders in these states do not count towards revenue.
NON_REVENUE_STATUSES = [Order.Status.CANCELLED, Order.Status.REFUNDED]


def dashboard_stats():
    """
    Three queries in total: status counts, daily revenue, customer counts.
    All dates are in the project time zone (settings.TIME_ZONE).
    """
    today       = timezone.localdate()
    yesterday   = today - timedelta(days=1)
    month_start = today.replace(day=1)
    chart_start = today - timedelta(days=CHART_DAYS - 1)
    zero        = Decimal('0.00')

    def start_of(day):
        return timezone.make_aware(datetime.combine(day, time.min))

    # order_by() clears Meta.ordering, which would otherwise break GROUP BY
    order_counts = {value: 0 for value in Order.Status.values}
    for row in Order.objects.order_by().values('status').annotate(n=Count('id')):
        order_counts[row['status']] = row['n']

    # One grouped query covers the chart, today, yesterday and month-to-date.
    # Filtering on the raw datetime keeps the placed_at index usable.
    rows = (
        Order.objects
        .filter(placed_at__gte=start_of(min(chart_start, month_start, yesterday)))
        .exclude(status__in=NON_REVENUE_STATUSES)
        .order_by()
        .annotate(day=TruncDate('placed_at'))
        .values('day')
        .annotate(revenue=Sum('total'))
    )
    daily = {row['day']: row['revenue'] for row in rows}

    customers = Customer.objects.aggregate(
        total=Count('id'),
        new_this_month=Count('id', filter=Q(created_at__gte=start_of(month_start))),
    )

    chart_days = [chart_start + timedelta(days=i) for i in range(CHART_DAYS)]

    return {
        'today_revenue':       f"{daily.get(today, zero):.2f}",
        'yesterday_revenue':   f"{daily.get(yesterday, zero):.2f}",
        'month_revenue':       f"{sum((v for d, v in daily.items() if d >= month_start), zero):.2f}",
        'pending_orders':      order_counts[Order.Status.PENDING],
        'total_customers':     customers['total'],
        'new_customers_month': customers['new_this_month'],
        'order_counts':        order_counts,
        # numbers (not strings) so the chart can plot them directly
        'revenue_chart': [
            {'date': day.isoformat(), 'revenue': float(daily.get(day, zero))}
            for day in chart_days
        ],
    }