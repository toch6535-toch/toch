from django.http import HttpResponse
from django.shortcuts import render
from .models import Blog, Category, Comment
from django.shortcuts import render , get_object_or_404, redirect

# Create your views here.
def index(request):
    post = Blog.objects.order_by('-id')
    main_post = Blog.objects.filter(main_post=True).order_by('-id')[:1]
    recent = Blog.objects.filter(section = 'Recent').order_by('-id')[:5]
    popular = Blog.objects.filter(section='Popular').order_by('-id')[0:5]
    category = Category.objects.all()

    context = {
        'post':post,
        'main_post':main_post,
        'recent':recent,
        'category':category,
        'popular': popular
    }

    return render (request, "index.html", context)


def category(request, slug):
    cat = category.objects.all()
    blog_cat = category.objects.filter(slug=slug)
    context = {
        'cat':cat,
        'active_category':slug,
        "blog_cat":blog_cat,
    }
    return render (request, 'category.html', context)


def blog_detail(request, slug):
    category = Category.objects.all()
    post = get_object_or_404(Blog, blog_slug=slug)
    
    # Fetch all comments belonging to this post
    comments = Comment.objects.filter(post=post).order_by('-date')

    context = {
        'post': post,
        'category': category,
        'cat': category,
        'comments': comments,  # Passed to template
    }
    return render(request, "blog_detail.html", context)


def add_comment(request, slug):
    if request.method == 'POST':
        post = get_object_or_404(Blog, blog_slug=slug)
        
        # Read exact matching names from your HTML form
        name = request.POST.get("InputName")
        email = request.POST.get("InputEmail", "")
        website = request.POST.get("InputWeb", "")
        comment_text = request.POST.get("InputComment")
        parent_id = request.POST.get('parent_id')
        parent_comment = None

        if name and comment_text:
            if parent_id and str(parent_id).isdigit():
                parent_comment = Comment.objects.filter(id=int(parent_id)).first()

            # Save the new comment record
            Comment.objects.create(
                post=post,
                name=name,
                email=email,
                website=website,
                comment=comment_text,
                parent=parent_comment
            )

        return redirect('blog_detail', slug=post.blog_slug)

    return redirect('blog_detail', slug=slug)