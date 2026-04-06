from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import TodoForm
from .models import Todo

# Create your views here.
@login_required(login_url='/')
def dashboard(request):
    todo_form = TodoForm()

    if request.method == 'GET':
        username = request.user.username

        todos = Todo.objects.all()

        context = {
            'username': username,
            'todos': todos,
            'form': todo_form,
        }

        return render(request, 'dashboard.html', context)
    

@login_required(login_url='/')
def save_todo(request):
    if request.method == 'POST':
        todo_form = TodoForm(data=request.POST)

        if todo_form.is_valid():
            # proper way of handling user inputs
            todo_data = todo_form.cleaned_data['todo']
            desc_data = todo_form.cleaned_data['description']
            #link todo to the logged in user
            user_data = request.user

            Todo.objects.create(
                todo=todo_data,
                description=desc_data,
                user=user_data,
            )

            messages.success(request, "Todo has been saved")
            return redirect('core:dashboard')
        else:
            messages.error(request, "Form did not validate. Please try again.")
            return redirect('core:dashboard')
    