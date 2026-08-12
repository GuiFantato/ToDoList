# from django.contrib.auth.models import User
from django import forms
from django.contrib.auth.forms import UserCreationForm
from todos.models import Task, Tag


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = (
            "content",
            "deadline",
            "is_done",
            "tags",
        )

        widgets = {
            "content": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Wash the dishes",
            }),

            "deadline": forms.DateTimeInput(
                format="%Y-%m-%dT%H:%M",
                attrs={
                    "class": "form-control",
                    "type": "datetime-local",
                },
            ),

            "is_done": forms.CheckboxInput(attrs={
                "class": "form-check-input",
            }),

            "tags": forms.SelectMultiple(attrs={
                "class": "form-select",
                "size": 5,
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["deadline"].input_formats = [
            "%Y-%m-%dT%H:%M"
        ]


class TagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = ("name",)

        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Cleaning",
            }),
        }