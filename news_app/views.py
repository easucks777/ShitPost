from .models import Post, Category, Advertisement
from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect # Добавь get_object_or_404
from django.contrib import messages
from .forms import SuggestNewsForm


def news_page(request):
    categories = Category.objects.all()
    posts = Post.objects.all().order_by('-created_at')

    # Получаем список выбранных категорий
    selected_categories = request.GET.getlist('category')

    if selected_categories:
        # Фильтруем, если список не пуст
        posts = posts.filter(category_id__in=selected_categories)

    # Логика поиска
    search_query = request.GET.get('search')
    if search_query:
        posts = posts.filter(
            Q(title__icontains=search_query) |
            Q(content__icontains=search_query)
        )

    context = {
        'categories': categories,
        'posts': posts,
        'selected_categories': selected_categories,
    }

    # ВАЖНО: убедись, что эта строка находится в самом конце функции без лишних отступов
    return render(request, 'news.html', context)


from .models import Post, Category, Advertisement  # Добавь Advertisement


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    # Берем одну случайную активную рекламу
    ad = Advertisement.objects.filter(is_active=True).order_by('?').first()

    return render(request, 'post_detail.html', {
        'post': post,
        'ad': ad
    })


def suggest_news(request):
    if request.method == 'POST':
        form = SuggestNewsForm(request.POST)
        if form.is_valid():
            # Здесь можно логику отправки письма админу
            # Пока просто выводим уведомление
            messages.success(request, 'Спасибо! Ваша новость отправлена. Мы рассмотрим этот абсурд в ближайшее время.')
            return redirect('news_page')
    else:
        form = SuggestNewsForm()

    return render(request, 'suggest_news.html', {'form': form})
def about_page(request):
    return render(request, 'about.html')