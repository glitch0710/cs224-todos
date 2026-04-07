from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator

from .forms import TodoForm, TodoUpdateForm
from .models import Todo

# Create your views here.
@login_required(login_url='/')
def dashboard(request):
    todo_form = TodoForm()

    if request.method == 'GET':
        username = request.user.username

        # get todos for logged in user and where status is 0 or False for pending or incomplete
        todos = Todo.objects.filter(user=request.user, status=False, is_deleted=False).order_by('-date_created')

        if request.GET.get("search"):
            todos = Todo.objects.filter(user=request.user, status=False, is_deleted=False, todo__icontains=request.GET.get("search")).order_by('-date_created')

        paginator = Paginator(todos, 6)
        page_number = request.GET.get("page")
        page_obj = paginator.get_page(page_number)

        context = {
            'username': username,
            'todos': page_obj,
            'form': todo_form,
            'count': paginator.count,
            'search': request.GET.get("search")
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
        

@login_required(login_url='/')
def edit_todo(request, pk):
    todo = get_object_or_404(Todo, pk=pk)

    if request.method == 'GET':
        edit_todo_form = TodoUpdateForm(instance=todo)

        context = {
            'form': edit_todo_form,
        }

        return render(request, 'edittodo.html', context)
    else:
        edit_todo_form = TodoUpdateForm(instance=todo, data=request.POST)

        if edit_todo_form.is_valid():
            # proper way of handling user inputs
            todo_data = edit_todo_form.cleaned_data['todo']
            desc_data = edit_todo_form.cleaned_data['description']
            status_data = edit_todo_form.cleaned_data['status']

            # saving updated data
            todo.todo = todo_data
            todo.description = desc_data
            todo.status = status_data

            todo.save()

            messages.success(request, "Todo has been updated")
            return redirect('core:dashboard')
        else:
            messages.error(request, "Form did not validate. Please try again.")
            return redirect('core:dashboard')


@login_required(login_url='/')
def delete_todo(request, pk):
    if request.method == 'POST':
        delete_todo = get_object_or_404(Todo, pk=pk)

        try:
            delete_todo.delete()

            messages.success(request, "Todo has been deleted")
            return redirect('core:dashboard')
        except Exception:
            messages.error(request, "Error upon deleting todo. Please try again.")
            return redirect('core:dashboard')
        

        