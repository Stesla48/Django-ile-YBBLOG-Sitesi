from django.shortcuts import render,HttpResponse,redirect,get_object_or_404
from django.urls import reverse
from .forms import ArticleForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Article,Comment
# Create your views here.

def article(request):
    keyword = request.GET.get("keyword")

    if keyword:
        article = Article.objects.filter(title__contains = keyword)
        return render(request,"articles.html",{"article":article})
    
    article = Article.objects.all()

    return render(request,"articles.html",{"article":article})


def index(request):
    return render(request,"index.html")

def about(request):
    return render(request,"about.html")


@login_required(login_url= "user:login")
def dashboard(request):
    articles = Article.objects.filter(author = request.user)

    context = {
        "articles":articles
    }
    
    return render(request,"dashboard.html",context)

@login_required(login_url= "user:login")
def addArticle(request):
    form=ArticleForm(request.POST or None,request.FILES or None)

    if form.is_valid():
        article = form.save(commit=False)

        article.author = request.user

        article.save()

        messages.success(request,"Makale Başarıyla Oluşturuldu.")
        return redirect("article:dashboard")
    

    return render(request,"addarticle.html",{"form":form})

def detail(request,id):
    #article = Article.objects.filter(id = id).first()
    article = get_object_or_404(Article,id = id)

    comments=article.comments.all()
    return render(request,"detail.html",{"article":article,"comments":comments})

    

@login_required(login_url= "user:login")
def updateArticle(request,id):
    article = get_object_or_404(Article,id = id)

    form=ArticleForm(request.POST or None,request.FILES or None,instance=article)
    if form.is_valid():
        article = form.save(commit=False)

        article.author = request.user

        article.save()

        messages.success(request,"Makale Başarıyla Güncellendi.")
        return redirect("article:dashboard")
    

    return render(request,"update.html",{"form":form})

@login_required(login_url= "user:login")
def deleteArticle(request,id):
    article = get_object_or_404(Article,id = id)

    article.delete()

    messages.success(request,"Makale Başarıyla Silindi.")
    return redirect("article:dashboard")

def add_comment(request,id):
    article=get_object_or_404(Article,id=id)

    if request.method == "POST":
        comment_author=request.POST.get("comment_author")
        comment_content=request.POST.get("comment_content")

        new_comment=Comment(comment_author=comment_author,comment_content=comment_content)

        new_comment.article=article

        new_comment.save()
        return redirect(reverse("article:detail",kwargs={"id":id}))  #ne oldu: /article/detail/15
    