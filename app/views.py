from django.shortcuts import render

# Create your views here.
def test(request):
    d={'name':'Neha','age':23}
    return render(request,'test.html',context=d)
