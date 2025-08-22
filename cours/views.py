import email
from os import name
from django.shortcuts import render, redirect, get_object_or_404
from django.core.mail import send_mail
from django.contrib import messages
from .forms import ContactForm
from .models import Cours
from django.db.models import Q
from django.core.paginator import Paginator
#from .forms import ClientForm

def cours_list(request):

    return render(request, 'formation/accueil.html', {'cours_list':cours_list})

def detail(request, slug):
    cours = get_object_or_404(Cours.objects.prefetch_related('medias'), slug=slug)
    return render(request, 'cours/cours.html', {'cours': cours})


#def category_list(request, slug):
#    category = get_object_or_404(Cours_Category, slug=slug)
#    cours = Cours.objects.filter(category=category).prefetch_related('medias')
#
#    return render(request, 'formation/accueil.html', {
#        'category': category,
#        'categories': Cours_Category.objects.all().order_by('name'),
#        'cours_list': cours,  # ← il faut ça pour afficher les cours dans le template
#    })

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']

            full_message = f"Message de : {name}\nEmail : {email}\n\n{message}"

            send_mail(
                subject=f"Message du formulaire de contact - {name}",
                message=full_message,
                from_email=email,
                recipient_list=['kafandor644@gmail.com'],
            )
            messages.success(request, 'Votre message a été envoyé avec succès.')
            return redirect('contact')
    else:
        form = ContactForm()
    
    return render(request, 'contact/form.html', {'form': form,})
