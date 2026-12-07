import json
import logging

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import CarMake, CarModel
from .populate import initiate
from .restapis import analyze_review_sentiments, get_request, post_review

logger = logging.getLogger(__name__)


@csrf_exempt
def login_user(request):
    data = json.loads(request.body)
    username = data['userName']
    user = authenticate(username=username, password=data['password'])
    result = {"userName": username}
    if user is not None:
        login(request, user)
        result["status"] = "Authenticated"
    return JsonResponse(result)


def logout_request(request):
    logout(request)
    return JsonResponse({"userName": ""})


@csrf_exempt
def registration(request):
    data = json.loads(request.body)
    username = data['userName']
    if User.objects.filter(username=username).exists():
        return JsonResponse(
            {"userName": username, "error": "Already Registered"})
    user = User.objects.create_user(
        username=username, first_name=data['firstName'],
        last_name=data['lastName'], password=data['password'],
        email=data['email'])
    login(request, user)
    return JsonResponse({"userName": username, "status": "Authenticated"})


def get_cars(request):
    # Fill the database the first time
    if CarMake.objects.count() == 0:
        initiate()
    cars = [{"CarMake": car.car_make.name, "CarModel": car.name}
            for car in CarModel.objects.select_related('car_make')]
    return JsonResponse({"CarModels": cars})


def get_dealerships(request, state="All"):
    endpoint = "/fetchDealers" if state == "All" else f"/fetchDealers/{state}"
    return JsonResponse({"status": 200, "dealers": get_request(endpoint) or []})


def get_dealer_details(request, dealer_id):
    dealer = get_request(f"/fetchDealer/{dealer_id}") or []
    return JsonResponse({"status": 200, "dealer": dealer})


def get_dealer_reviews(request, dealer_id):
    reviews = get_request(f"/fetchReviews/dealer/{dealer_id}") or []
    for review in reviews:
        result = analyze_review_sentiments(review['review'])
        review['sentiment'] = result['sentiment']
    return JsonResponse({"status": 200, "reviews": reviews})


@csrf_exempt
def add_review(request):
    # Only logged in users can post a review
    if not request.user.is_authenticated:
        return JsonResponse({"status": 403, "message": "Unauthorized"})
    try:
        post_review(json.loads(request.body))
        return JsonResponse({"status": 200})
    except Exception as err:
        logger.error("Could not post review: %s", err)
        return JsonResponse(
            {"status": 500, "message": "Error in posting review"})
