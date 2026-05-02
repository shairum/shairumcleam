from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from .forms import AddServiceForm
from django.contrib.auth.decorators import login_required
from .models import Service, Category, TagPost
from django.conf import settings
from django.http import JsonResponse, Http404
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json
from .yandex_gpt import yandex_gpt
from django.contrib import messages

def rpi(request):
    services = Service.published.all()[:3]
    return render(request, 'rpi.html', {'services': services})

def about(request):
    return render(request, 'about.html')

def catalog(request):
    services = Service.published.all()
    categories = Category.objects.all()
    tags = TagPost.objects.all()
    return render(request, 'catalog.html', {
        'services': services,
        'categories': categories,
        'tags': tags,
        'cat_selected': 0,
        'total_count': services.count(),
    })

def service_detail(request, service_slug):
    try:
        if request.user.is_authenticated:
            service = get_object_or_404(Service, slug=service_slug)
            if service.is_published == Service.Status.DRAFT and service.author != request.user:
                messages.warning(request, 'Эта услуга находится в черновике и временно недоступна.')
                return redirect('catalog')
        else:
            service = get_object_or_404(Service, slug=service_slug, is_published=Service.Status.PUBLISHED)
    except Http404:
        messages.error(request, 'Услуга не найдена или ещё не опубликована.')
        return redirect('catalog')
    
    return render(request, 'service_detail.html', {'service': service})

def show_category(request, cat_slug):
    category = get_object_or_404(Category, slug=cat_slug)
    services = Service.published.filter(cat_id=category.pk)
    categories = Category.objects.all()
    tags = TagPost.objects.all()
    return render(request, 'catalog.html', {
        'services': services,
        'categories': categories,
        'tags': tags,
        'cat_selected': category.pk,
        'selected_category_name': category.name,
        'total_count': Service.published.count(),
    })

def show_tag_servicelist(request, tag_slug):
    tag = get_object_or_404(TagPost, slug=tag_slug)
    services = tag.services.filter(is_published=Service.Status.PUBLISHED)
    categories = Category.objects.all()
    tags = TagPost.objects.all()
    return render(request, 'catalog.html', {
        'services': services,
        'categories': categories,
        'tags': tags,
        'cat_selected': None,
        'total_count': Service.published.count(),
    })

@login_required
def add_service(request):
    if request.method == 'POST':
        form = AddServiceForm(request.POST, request.FILES)
        if form.is_valid():
            service = form.save(commit=False)
            service.author = request.user
            service.save()
            form.save_m2m()
            if service.is_published == Service.Status.PUBLISHED:
                return redirect('service_detail', service_slug=service.slug)
            else:
                messages.success(request, f'Услуга "{service.title}" сохранена как черновик. Она будет видна после публикации.')
                return redirect('catalog')
    else:
        form = AddServiceForm()
    
    categories = Category.objects.all()
    tags = TagPost.objects.all()
    
    return render(request, 'add_service.html', {
        'form': form,
        'categories': categories,
        'tags': tags,
        'title': 'Добавление услуги',
    })

def map_view(request):
    return render(request, 'map.html', {
        'YANDEX_MAPS_API_KEY': settings.YANDEX_MAPS_API_KEY
    })

def chat_view(request):
    return render(request, 'chat.html')

@csrf_exempt
@require_http_methods(["POST"])
def chat_api(request):
    try:
        data = json.loads(request.body)
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return JsonResponse({
                'success': False,
                'error': 'Сообщение не может быть пустым'
            }, status=400)
        
        response = yandex_gpt.generate_response(user_message)
        
        return JsonResponse({
            'success': True,
            'response': response
        })
        
    except json.JSONDecodeError:
        return JsonResponse({
            'success': False,
            'error': 'Неверный формат запроса'
        }, status=400)
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)