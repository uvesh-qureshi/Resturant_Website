from django.shortcuts import render
from django.http import HttpResponse
from Base_App.models import BookTable, AboutUs, Feedback, ItemList, Item

import os

# Home Page
def HomeView(request):
    items = Item.objects.all()          # ✅ Fixed
    item_list = ItemList.objects.all()  # ✅ variable name list se change kar diya (list python ka reserved word hai)
    review = Feedback.objects.all()
    return render(request, 'home.html', {'items': items, 'list': item_list, 'review': review})


# About Page
def AboutView(request):
    data=AboutUs.objects.all()


    return render(request, 'about.html',{'data':data})


# Menu Page
def MenuView(request):
    items = Item.objects.all()          # ✅ Fixed
    item_list = ItemList.objects.all()
    return render(request, 'menu.html', {'items': items, 'list': item_list})


# Book Table Page
def BookTableView(request):
    # Pass the API key to the template
    GOOGLE_MAPS_API_KEY = os.getenv('GOOGLE_MAPS_API_KEY')


    if request.method == 'POST':
        name = request.POST.get('user_name')
        phone_number = request.POST.get('phone_number')
        email = request.POST.get('user_email')
        total_person = request.POST.get('total_person')
        booking_data = request.POST.get('booking_data')

        # Validate the form data
        if name != '' and len(phone_number) == 10 and email != '' and total_person != '0' and booking_data != '':
            # Save the booking data to the database
            data = BookTable(Name=name, Phone_number=phone_number,
                             Email=email, Total_person=total_person,
                             Booking_date=booking_data)
            data.save()
    return render(request, 'book_table.html')


# # Feedback Page
# def FeedbackView(request):
#     return render(request, 'feedback.html')

def FeedbackView(request):
    if request.method == 'POST':
        # Get data from the form
        name = request.POST.get('User_name')
        feedback = request.POST.get('Description')  # Assuming 'Feedback' field is a description
        rating = request.POST.get('Rating')
        image = request.FILES.get('Selfie')  # 'Selfie' field from the form

        # Print to check the values
        print('-->', name, feedback, rating, image)

        # Check if the name is provided
        if name != '':
            # Save the feedback data to the Feedback model
            feedback_data = Feedback(
                User_name=name,
                Description=feedback,
                Rating=rating,
                Image=image  # Save the uploaded image
            )
            feedback_data.save()

            # Add success message
                      # Optionally, you can redirect or return a success message
            return render(request, 'feedback.html', {'success': 'Feedback submitted successfully!'})

    return render(request, 'feedback.html')