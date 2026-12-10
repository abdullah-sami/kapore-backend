# Graph Report - kapore_backend  (2026-12-07)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 601 nodes · 1378 edges · 42 communities (15 shown, 27 thin omitted)
- Extraction: 78% EXTRACTED · 22% INFERRED · 0% AMBIGUOUS · INFERRED: 309 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ee64b44f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- inventory/views.py
- accounting/views.py
- finance/views.py
- admin_panel/views.py
- customers/views.py
- django_db
- django_apps
- CartItemSerializer
- StandardPagination
- Order
- sales/serializers.py
- Coupon
- Cart
- manage.py
- sales/views.py
- sales/signals.py
- sales/urls.py

## God Nodes (most connected - your core abstractions)
1. `AdminJWTAuthentication` - 45 edges
2. `IsAdminUser` - 42 edges
3. `StandardPagination` - 26 edges
4. `AdminUser` - 23 edges
5. `Order` - 22 edges
6. `CustomerJWTAuthentication` - 21 edges
7. `Payment` - 20 edges
8. `Product` - 16 edges
9. `JournalEntry` - 16 edges
10. `ProductVariant` - 15 edges

## Surprising Connections (you probably didn't know these)
- `AdminCategoryDetailView` --uses--> `IsAdminUser`  [INFERRED]
  apps/inventory/views.py → common/permissions.py
- `AdminCategoryListCreateView` --uses--> `IsAdminUser`  [INFERRED]
  apps/inventory/views.py → common/permissions.py
- `AdminProductDetailView` --uses--> `IsAdminUser`  [INFERRED]
  apps/inventory/views.py → common/permissions.py
- `AdminProductImageView` --uses--> `IsAdminUser`  [INFERRED]
  apps/inventory/views.py → common/permissions.py
- `AdminProductListCreateView` --uses--> `StandardPagination`  [INFERRED]
  apps/inventory/views.py → common/pagination.py

## Import Cycles
- None detected.

## Communities (42 total, 27 thin omitted)

### Community 0 - "inventory/views.py"
Cohesion: 0.05
Nodes (47): Category, Meta, Product, Meta, ProductImage, Meta, ProductVariant, Meta (+39 more)

### Community 1 - "accounting/views.py"
Cohesion: 0.05
Nodes (35): Command, Account, Meta, Type, JournalEntry, Meta, JournalLine, Meta (+27 more)

### Community 2 - "finance/views.py"
Cohesion: 0.07
Nodes (43): AdminJWTAuthentication, Expense, Meta, ExpenseCategory, Meta, Payment, Meta, Method (+35 more)

### Community 3 - "admin_panel/views.py"
Cohesion: 0.06
Nodes (24): get_tokens_for_admin(), Command, ActivityLog, Meta, AdminUser, Meta, Role, ActivityLogSerializer (+16 more)

### Community 4 - "customers/views.py"
Cohesion: 0.07
Nodes (25): CustomerJWTAuthentication, get_tokens_for_customer(), Customer, Meta, CustomerAddress, Label, Meta, CustomerSession (+17 more)

### Community 5 - "django_db"
Cohesion: 0.14
Nodes (12): Migration, Migration, Migration, Migration, Migration, Migration, BaseModel, Meta (+4 more)

### Community 6 - "django_apps"
Cohesion: 0.09
Nodes (6): AccountingConfig, AdminPanelConfig, CustomersConfig, FinanceConfig, InventoryConfig, SalesConfig

### Community 7 - "CartItemSerializer"
Cohesion: 0.13
Nodes (9): CartItem, Meta, CartItemCreateSerializer, CartItemSerializer, Meta, CartItemUpdateSerializer, CartItemCreateView, CartItemDetailView (+1 more)

### Community 8 - "StandardPagination"
Cohesion: 0.19
Nodes (3): OrderListSerializer, Meta, StandardPagination

### Community 9 - "Order"
Cohesion: 0.20
Nodes (12): Order, Meta, PaymentStatus, Status, GuestOrderTrackSerializer, OrderSerializer, Meta, OrderStatusUpdateSerializer (+4 more)

### Community 10 - "sales/serializers.py"
Cohesion: 0.17
Nodes (12): BillingInfo, Meta, OrderItem, Meta, OrderStatusLog, Meta, BillingInfoSerializer, Meta (+4 more)

### Community 11 - "Coupon"
Cohesion: 0.22
Nodes (7): Coupon, DiscountType, Meta, CouponSerializer, Meta, AdminCouponDetailView, AdminCouponListCreateView

### Community 12 - "Cart"
Cohesion: 0.23
Nodes (6): Cart, Meta, CartSerializer, Meta, CartMergeView, CartView

### Community 14 - "sales/views.py"
Cohesion: 0.29
Nodes (4): CheckoutSerializer, build_variant_label(), generate_order_number(), CheckoutView

### Community 17 - "sales/urls.py"
Cohesion: 0.29
Nodes (5): ApplyCouponSerializer, AdminOrderListView, ApplyCouponView, CartSessionView, CustomerOrderListView

## Knowledge Gaps
- **27 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `AdminJWTAuthentication` connect `finance/views.py` to `inventory/views.py`, `accounting/views.py`, `admin_panel/views.py`, `Order`, `Coupon`, `sales/views.py`, `sales/urls.py`?**
  _High betweenness centrality (0.125) - this node is a cross-community bridge._
- **Are the 36 inferred relationships involving `AdminJWTAuthentication` (e.g. with `AccountDetailView` and `AccountListCreateView`) actually correct?**
  _`AdminJWTAuthentication` has 36 INFERRED edges - model-reasoned connections that need verification._
- **Should `inventory/views.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05107252298263534 - nodes in this community are weakly interconnected._
- **Why does `IsAdminUser` connect `finance/views.py` to `inventory/views.py`, `accounting/views.py`, `admin_panel/views.py`, `customers/views.py`, `Order`, `Coupon`, `sales/views.py`, `sales/urls.py`?**
  _High betweenness centrality (0.089) - this node is a cross-community bridge._
- **Are the 33 inferred relationships involving `IsAdminUser` (e.g. with `AccountDetailView` and `AccountListCreateView`) actually correct?**
  _`IsAdminUser` has 33 INFERRED edges - model-reasoned connections that need verification._
- **Should `accounting/views.py` be split into smaller, more focused modules?**
  _Cohesion score 0.053554040895813046 - nodes in this community are weakly interconnected._
- **Why does `CustomerJWTAuthentication` connect `customers/views.py` to `finance/views.py`, `CartItemSerializer`, `Order`, `Cart`, `sales/views.py`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._