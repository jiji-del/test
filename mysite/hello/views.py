from django.http import HttpResponse

# Create your views here.
# 简单首页视图
def home(request):
	return HttpResponse("Hello, Django!")
