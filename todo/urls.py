from django.urls import path
from .views import todo_list, complete_task,delete_task
urlpatterns = [
    path('', todo_list, name= 'todo_list'),
    path('complete/<int:todo_id>/', complete_task, name= 'complete_task'),
    path('delete/<int:todo_id>/', delete_task, name= 'delete_task'),
]

