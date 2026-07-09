from .import views
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static



urlpatterns = [
    path('',views.homepage,name='homepage'),
    path('category/',views.category,name='category_page'),
    path('createcategory/',views.createcategory,name='create_category'),
    path('editcategory/<int:id>/',views.editcategory,name='edit_category'),
    path('deletecategory/<int:id>/',views.deletecategory,name='delete_category'),
	path('productpage/',views.productpage,name='product_page'),
	path('productcreate/',views.productcreate,name='product_create'),
	path('productedit/<int:id>/',views.productedit,name='product_edit'),
	path('productdelete/<int:id>/',views.productdelete,name='product_delete'),

]

	 
if settings.DEBUG:
    	urlpatterns += static(settings.MEDIA_URL,
                            document_root=settings.MEDIA_ROOT)
