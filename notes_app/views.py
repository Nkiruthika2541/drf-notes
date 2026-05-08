
from notes_app.models import NOTES
from notes_app.forms import Create_Note
from django.shortcuts import render,redirect, get_object_or_404
from django.http import HttpResponse


def home(request):
  notes = NOTES.objects.all()
  return render(request,'home.html',{'notes':notes})
  
  
def create(request):  
  if request.method == 'POST':
    form = Create_Note(request.POST)
    if form.is_valid():
      form.save()
      return redirect('home')
      
  form = Create_Note()
  return render(request,'create.html',{'form':form})
  
  
def update(request,id):  
  req_note = get_object_or_404(NOTES, id = id)
  
  if request.method == 'POST':  
    form = Create_Note(request.POST,instance = req_note)
    if form.is_valid():
      form.save()
      return redirect('home')
      
  form = Create_Note(instance = req_note)
  return render(request,'update.html',{'form':form})
  
def delete(request,id):  
  req_note = get_object_or_404(NOTES, id = id)
  
  if request.method == 'POST':  
    req_note.delete()
    return redirect('home')
      
  return render(request,'delete.html',{'form':req_note})