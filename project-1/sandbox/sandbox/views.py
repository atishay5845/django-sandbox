from django.http import HttpResponse
from django.shortcuts import render

def form(request):
  csrf_token = get_token(request)
  return HttpResponse(
    """
    <form method="post">
      <input type="hidden" name="csrfmiddlewaretoken" value="{csrf_token}">
      <input type="text" name="username" placeholder="username">
      <button type="submit">Submit</button>
    </form>
    """
  )

def about(request):
  context={
    "name":"rahul",
    "age":"20",
    "city":"jaipur",
    "country":"india"
  }
  return render(request, 'about.html',context)

def base(request):
  return render(request, 'base.html')

# def exam(request, subjectName):
#     return HttpResponse(f"Exam for subject: {subjectName}")

# def student(request, id):
#     return HttpResponse(f"Student ID: {id}")

# def result(request):
#     roll = request.GET.get('roll')
#     semester = request.GET.get('semester')
#     return HttpResponse(f"Result for Roll: {roll}, Semester: {semester}")

# def hallticket(request, id):
#     return HttpResponse(f"Hall Ticket ID: {id} is valid")

# def examDuration(request):
#     subjectName = request.GET.get('subjectName')
#     duration = request.GET.get('duration')
#     return HttpResponse(f"Subject: {subjectName} | Duration: {duration} Minutes")



































































































# def home(request):
#     #return HttpResponse("Hello, World!, this is the home page of the sandbox application.")
#     return render(request, 'index.html')

# def about(request):
#     return HttpResponse("Hello, World!, this is the about page of the sandbox application.")

# def contact(request):
#     return HttpResponse("Hello, World!, this is the contact page of the sandbox application.")



# def animaldict(request):
#     animals = {
#         "animal1": "Dog",
#         "animal2": "Cat",
#         "animal3": "Elephant"
#     }

#     content = "<h1>Animal Dictionary</h1>"

#     for key, value in animals.items():
#         content += f"<p>{key}: {value}</p>"

#     return HttpResponse(content)

# # func to check item in dictionary or not based on url parameter

# items = {
#     "item1": "Apple",
#     "item2": "Banana",
#     "item3": "Orange"
# }
# def check_item(request, item):
#     if item in items:
#         return HttpResponse(f"The item '{item}' is in the dictionary.")
#     else:
#         return HttpResponse(f"The item '{item}' is not in the dictionary.")

# # check grade according to marks according to url para

# def check_grade(request, marks):
#     if marks >= 90:
#         return HttpResponse("Grade A")
#     elif marks >= 80:
#         return HttpResponse("Grade B")
#     elif marks >= 70:
#         return HttpResponse("Grade C")
#     elif marks >= 60:
#         return HttpResponse("Grade D")
#     else:
#         return HttpResponse("Grade F")

    

# food = {
#     'pizza':{'name':'Pizza','price':10},
#     'burger':{'name':'Burger','price':5},
#     'fries':{'name':'Fries','price':3}
# }
# def menu(request,item):
#     if item in food:
#         data = food[item]
#         return HttpResponse(f"Name: {data['name']}, Price: {data['price']}")
#     else:
#         return HttpResponse("Item not found")

# # now three exercise on re_path make 3 functions to handle them

# def email(request,email):
#     return HttpResponse(f"Email: {email}")

# def phone(request,phone):
#     return HttpResponse(f"Phone: {phone}")

# def query(request):
#     brand = request.GET.get('brand')
#     return HttpResponse(f"Brand: {brand}")
