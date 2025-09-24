from django.shortcuts import render
from .forms import QuoteRequestForm
from .whatsapp_quote import send_whatsapp_quote


# Create your views here.
def base(request):
    return render(request, 'base.html')

def get_quote(request):
    if request.method == 'POST':
        form = QuoteRequestForm(request.POST)
        if form.is_valid():
            quote= form.save()
            send_whatsapp_quote(quote)
            return render(request, 'core/quote_success.html')  # make a success page
    else:
        form = QuoteRequestForm()
    
    return render(request, 'core/get_quote.html', {'form': form})


def homepage(request):
    return render(request, 'core/homepage.html')

def terms_of_service(request):
    return render(request, 'ToS.html')

def privacy_policy(request):
    return render(request, 'privacy_policy.html')

def our_team(request):
    return render(request, 'core/our_team.html')
def return_policy(request):
    return render(request, 'return_policy.html')
