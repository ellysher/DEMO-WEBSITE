from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.urls import reverse
from django.http import HttpResponseRedirect
from .forms import ProjectForm
from .models import Project, ProjectImage

def project_list(request):
    projects = Project.objects.all()
    return render(request, 'projects/projects.html', {'projects': projects})

def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    return render(request, 'projects/project_description.html', {'project': project})


@staff_member_required
def add_project(request):
    if request.method == "POST":
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save()
            for img in request.FILES.getlist("images"):
                ProjectImage.objects.create(project=project, image=img)
            return redirect("project_list")
    else:
        form = ProjectForm()
    return render(request, 'projects/add_project.html', {'form': form})


@staff_member_required
def edit_project(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == "POST":
        form = ProjectForm(request.POST, instance=project)
        images = request.FILES.getlist('images')
        if form.is_valid():
            project = form.save()
            if images:
                for image in images:
                    ProjectImage.objects.create(project=project, image=image)
            return redirect('project_list')
    else:
        form = ProjectForm(instance=project)
    return render(request, 'projects/edit_project.html', {'form': form, 'project': project})


# DELETE project
@staff_member_required
def delete_project(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == "POST":
        project.delete()
        return redirect('project_list')
    return redirect('project_list')