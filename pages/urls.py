from django.urls import path
from . import views   
app_name = "pages"

urlpatterns = [
    path("", views.home_page_view, name="home"),  
    path("about/", views.about_page_view, name="about"),
    path("404/", views.n404_page_view, name="404"),
    path("blog-detail/", views.blog_detail_page_view, name="blog-detail"),
    path("blog-list/", views.blog_list_page_view, name="blog-list"),
    path("cart/", views.cart_page_view, name="cart"),
    path("category/", views.category_page_view, name="category"),
    path("checkout/", views.checkout_page_view, name="checkout"),
    path("contact/", views.contact_page_view, name="contact"),
    path("dashboard/", views.dashboard_page_view, name="dashboard"),
    path("faq/", views.faq_page_view, name="faq"),
    path("login/", views.login_page_view, name="login"),
    path("product-detail/", views.product_detail_page_view, name="product-detail"),
    path("wishlist/", views.wishlist_page_view, name="wishlist"),
]
