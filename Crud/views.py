from django.shortcuts import render, redirect, get_object_or_404
from .models import Project
from .forms import ProjectForm

# -----HOMEPAGE-----
def homepage(request):
    return render(request, 'pages/homepage.html')

# -----READ-----
def project_list(request):
    project = Project.objects.all()
    return render(request, 'pages/project_list.html',{
        'project': project
    })

# -----CREATE-----
def project_create(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('project_list')
    else:
        form = ProjectForm()

    return render(request, 'pages/project_form.html', {
        'form': form,
        'page_title': 'Create Project'
    })

# -----UPDATE-----
def project_edit(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('project_list')
    else:
        form = ProjectForm()

    return render(request, 'pages/project_form.html', {
        'form': form,
        'page_title': 'Edit Project'
    })

# -----DELETE-----
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        project.delete()
        return redirect('project_list')

    return render(request, 'pages/project_delete_form.html', {
        'project': project
    })