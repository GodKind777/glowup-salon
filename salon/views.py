from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Service, Testimonial
from .forms import BookingForm


def home(request):
    featured_services = [
        {'name': 'Signature Haircut', 'price': '$65', 'icon': '✂️', 'desc': 'Precision cut tailored to your face shape'},
        {'name': 'Luxe Facial', 'price': '$95', 'icon': '✨', 'desc': 'Deep cleansing & rejuvenation treatment'},
        {'name': 'Hair Coloring', 'price': '$120+', 'icon': '🎨', 'desc': 'Balayage, highlights & full color'},
        {'name': 'Bridal Package', 'price': '$280', 'icon': '👰', 'desc': 'Complete hair, makeup & nails'},
        {'name': 'Manicure & Pedicure', 'price': '$75', 'icon': '💅', 'desc': 'Classic or gel with massage'},
        {'name': 'Keratin Treatment', 'price': '$180', 'icon': '💫', 'desc': 'Smooth, frizz-free hair for weeks'},
    ]
    testimonials = [
        {'name': 'Sophia M.', 'text': 'Absolutely love this place! My hair has never looked better. The team is so professional and the ambiance is stunning.', 'rating': 5, 'service': 'Hair Coloring'},
        {'name': 'Rachel T.', 'text': 'I came in for a facial and left feeling like a new person. The products they use are top-notch. Will definitely be back!', 'rating': 5, 'service': 'Luxe Facial'},
        {'name': 'Isabella K.', 'text': 'Booked the bridal package for my wedding day — everything was perfect. My bridesmaids were jealous! 10/10.', 'rating': 5, 'service': 'Bridal Package'},
    ]
    return render(request, 'salon/home.html', {
        'featured_services': featured_services,
        'testimonials': testimonials,
    })


def services(request):
    service_categories = [
        {
            'name': 'Hair Services',
            'icon': '✂️',
            'items': [
                {'name': "Women's Haircut & Style", 'price': '$65', 'duration': '60 min', 'desc': 'Wash, cut, blow-dry and style tailored to your look'},
                {'name': "Men's Haircut", 'price': '$35', 'duration': '30 min', 'desc': 'Classic or modern cut with hot towel finish'},
                {'name': 'Balayage / Highlights', 'price': '$145+', 'duration': '120 min', 'desc': 'Sun-kissed natural tones or bold dimensional color'},
                {'name': 'Full Color', 'price': '$95+', 'duration': '90 min', 'desc': 'Single-process root-to-tip color application'},
                {'name': 'Keratin Treatment', 'price': '$180', 'duration': '150 min', 'desc': 'Professional smoothing treatment, lasts 3–5 months'},
                {'name': 'Blowout', 'price': '$45', 'duration': '45 min', 'desc': 'Wash and blow-dry for silky, voluminous results'},
            ]
        },
        {
            'name': 'Skin & Face',
            'icon': '✨',
            'items': [
                {'name': 'Signature Facial', 'price': '$85', 'duration': '60 min', 'desc': 'Deep cleanse, exfoliate, and hydrate with premium serums'},
                {'name': 'Anti-Aging Facial', 'price': '$115', 'duration': '75 min', 'desc': 'Collagen-boosting treatment for radiant, youthful skin'},
                {'name': 'Acne Clear Treatment', 'price': '$95', 'duration': '60 min', 'desc': 'Targeted treatment to clear and prevent breakouts'},
                {'name': 'Eyebrow Shaping', 'price': '$25', 'duration': '20 min', 'desc': 'Wax, thread or tweeze — perfectly arched brows'},
                {'name': 'Lash Tint & Lift', 'price': '$65', 'duration': '45 min', 'desc': 'Curl and darken lashes without extensions'},
            ]
        },
        {
            'name': 'Nails',
            'icon': '💅',
            'items': [
                {'name': 'Classic Manicure', 'price': '$35', 'duration': '30 min', 'desc': 'Shape, buff, cuticle care, and polish'},
                {'name': 'Gel Manicure', 'price': '$50', 'duration': '45 min', 'desc': 'Long-lasting gel with UV cure — chip-free for weeks'},
                {'name': 'Classic Pedicure', 'price': '$45', 'duration': '45 min', 'desc': 'Soak, scrub, massage and polish'},
                {'name': 'Mani + Pedi Combo', 'price': '$75', 'duration': '75 min', 'desc': 'Full hands and feet treatment — best value'},
                {'name': 'Nail Art', 'price': '$15+', 'duration': '20+ min', 'desc': 'Custom designs, gems, and patterns add-on'},
            ]
        },
        {
            'name': 'Spa & Wellness',
            'icon': '🌿',
            'items': [
                {'name': 'Relaxation Massage', 'price': '$80', 'duration': '60 min', 'desc': 'Swedish full-body massage with aromatherapy oils'},
                {'name': 'Hot Stone Massage', 'price': '$110', 'duration': '75 min', 'desc': 'Warm basalt stones to melt tension and stress'},
                {'name': 'Bridal Package', 'price': '$280', 'duration': '240 min', 'desc': 'Hair, makeup, manicure, pedicure — your perfect day'},
                {'name': 'Glow & Go Package', 'price': '$160', 'duration': '180 min', 'desc': 'Facial + blowout + manicure — the ultimate refresh'},
            ]
        },
    ]
    return render(request, 'salon/services.html', {'categories': service_categories})


def booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "🎉 Your appointment has been booked! We'll confirm via email shortly.")
            return redirect('booking_success')
    else:
        form = BookingForm()
    return render(request, 'salon/booking.html', {'form': form})


def booking_success(request):
    return render(request, 'salon/booking_success.html')
