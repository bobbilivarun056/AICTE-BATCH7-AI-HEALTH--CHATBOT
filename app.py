from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Expanded lists for better results
workouts = {
    "weight_loss": {
        "beginner": [
            "Brisk Walking - 30 min",
            "Bodyweight Squats - 3x12",
            "Jumping Jacks - 3x20",
            "Stationary Bike - 20 min"
        ],
        "intermediate": [
            "HIIT - 20 min",
            "Pushups - 3x15",
            "Lunges - 3x12",
            "Burpees - 3x15"
        ],
        "advanced": [
            "Burpees - 4x20",
            "Mountain Climbers - 4x30",
            "Sprint Intervals - 20 min",
            "Box Jumps - 4x12"
        ]
    },
    "muscle_gain": {
        "beginner": [
            "Pushups - 3x10",
            "Bodyweight Squats - 3x10",
            "Plank - 45 sec",
            "Dumbbell Rows - 3x10"
        ],
        "intermediate": [
            "Bench Press - 4x10",
            "Deadlift - 3x8",
            "Pullups - 3x8",
            "Shoulder Press - 3x10"
        ],
        "advanced": [
            "Heavy Squats - 5x5",
            "Deadlift - 5x5",
            "Weighted Pullups - 4x10",
            "Barbell Rows - 4x8"
        ]
    }
}

diet_meals = {
    "indian": {
        "weight_loss": [
            "Oats Upma",
            "Vegetable Dalia",
            "Moong Dal Chilla",
            "Dal + Brown Rice",
            "Mixed Vegetable Sabzi + Roti"
        ],
        "muscle_gain": [
            "Paneer Bhurji",
            "Egg Curry + Roti",
            "Chole + Rice",
            "Chicken Curry + Roti",
            "Lentil Soup with Nuts"
        ]
    },
    "global": {
        "weight_loss": [
            "Grilled Chicken Salad",
            "Veggie Soup",
            "Quinoa Bowl",
            "Fruit Smoothie",
            "Steamed Vegetables + Rice"
        ],
        "muscle_gain": [
            "Grilled Chicken + Rice",
            "Egg Omelette + Toast",
            "Tuna Salad",
            "Peanut Butter Sandwich",
            "Greek Yogurt + Fruit"
        ]
    }
}


def generate_workout(goal, level):
    return random.sample(workouts[goal][level], 4)


def generate_diet(goal, culture, budget):
    key = "indian" if culture.lower() == "indian" else "global"
    meals = diet_meals[key].get(goal, [])
    
    if budget == "low":
        return random.sample(meals, min(3, len(meals)))
    else:
        return random.sample(meals, min(5, len(meals)))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    name = request.form["name"]
    age = request.form["age"]
    goal = request.form["goal"]
    level = request.form["level"]
    culture = request.form["culture"]
    budget = request.form["budget"]

    workout_plan = generate_workout(goal, level)
    diet_plan = generate_diet(goal, culture, budget)

    return render_template("result.html",
                           name=name,
                           workout=workout_plan,
                           diet=diet_plan)


if __name__ == "__main__":
    app.run(debug=True)