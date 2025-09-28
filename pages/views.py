from django.shortcuts import render

def home(r): return render(r, "index.html")
def blog(r): return render(r, "blog.html")
def archives(r): return render(r, "archives.html")
def demo(r): return render(r, "demo.html")
def page(r): return render(r, "page.html")
def single(r): return render(r, "single.html")

