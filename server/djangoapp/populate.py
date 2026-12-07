from .models import CarMake, CarModel

CARS = {
    'NISSAN': [('Pathfinder', 'SUV'), ('Qashqai', 'SUV'), ('Altima', 'SEDAN')],
    'Mercedes': [('A-Class', 'SEDAN'), ('C-Class', 'SEDAN'), ('GLE', 'SUV')],
    'Audi': [('A4', 'SEDAN'), ('Q5', 'SUV'), ('A6', 'WAGON')],
    'Kia': [('Sorento', 'SUV'), ('Carnival', 'WAGON'), ('Cerato', 'SEDAN')],
    'Toyota': [('Corolla', 'SEDAN'), ('Camry', 'SEDAN'), ('Kluger', 'SUV')],
}


def initiate():
    for make_name, models in CARS.items():
        make = CarMake.objects.create(
            name=make_name, description=f"{make_name} cars")
        for model_name, car_type in models:
            CarModel.objects.create(
                car_make=make, name=model_name, type=car_type, year=2023)
