from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from blog.views import index, page, post

namespace = 'blog'

urlpatterns = [
    path('', index, name='index'),
    path('post/', post, name='post'),
    path('page/', page, name='page'),
]