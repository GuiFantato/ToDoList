from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import generic
from todos.forms import TaskForm, TagForm
from todos.models import Tag, Task

# Create your views here.
class TaskListView(generic.ListView):
    model = Task
    template_name = 'todos/task_list.html'
    context_object_name = 'tasks'

    def get_queryset(self):
        return Task.objects.prefetch_related("tags").order_by(
            "is_done",
            "-created_at",
        )


class TaskDetailView(generic.DetailView):
    model = Task
    template_name = 'todos/task_detail.html'
    context_object_name = 'task'


class TaskCreateView(generic.CreateView):
    model = Task
    form_class = TaskForm
    template_name = "todos/task_form.html"
    success_url = reverse_lazy("todo:task-list")


class TaskUpdateView(generic.UpdateView):
    model = Task
    form_class = TaskForm
    template_name = "todos/task_form.html"
    success_url = reverse_lazy("todo:task-list")


class TaskDeleteView(generic.DeleteView):
    model = Task
    template_name = "todos/task_confirm_delete.html"
    success_url = reverse_lazy("todo:task-list")


def task_toggle_done(request, pk):
    task = get_object_or_404(Task, pk=pk)

    task.is_done = not task.is_done
    task.save()

    return redirect("todo:task-list")


class TagListView(generic.ListView):
    model = Tag
    template_name = "todos/tag_list.html"
    context_object_name = "tags"


class TagCreateView(generic.CreateView):
    model = Tag
    form_class = TagForm
    template_name = "todos/tag_form.html"
    success_url = reverse_lazy("todo:tag-list")


class TagUpdateView(generic.UpdateView):
    model = Tag
    form_class = TagForm
    template_name = "todos/tag_form.html"
    success_url = reverse_lazy("todo:tag-list")


class TagDeleteView(generic.DeleteView):
    model = Tag
    template_name = "todos/tag_confirm_delete.html"
    success_url = reverse_lazy("todo:tag-list")