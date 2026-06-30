from flask import Blueprint, render_template, request, redirect, url_for
from database import db
from models import Event, Registration

main = Blueprint("main", __name__)


# Home Page
@main.route("/")
def home():
    return render_template("index.html")


# View All Events
@main.route("/events")
def events():
    all_events = Event.query.all()
    return render_template("events.html", events=all_events)


# View Event Details
@main.route("/event/<int:id>")
def event_details(id):
    event = Event.query.get_or_404(id)
    return render_template("event_details.html", event=event)


# Register for an Event
@main.route("/register/<int:id>", methods=["GET", "POST"])
def register(id):
    event = Event.query.get_or_404(id)

    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]

        registration = Registration(
            name=name,
            email=email,
            phone=phone,
            event_id=id
        )

        db.session.add(registration)
        db.session.commit()

        return redirect(url_for("main.registrations"))

    return render_template("register.html", event=event)


# View Registrations
@main.route("/registrations")
def registrations():
    all_registrations = Registration.query.all()
    return render_template(
        "registrations.html",
        registrations=all_registrations
    )


# Cancel Registration
@main.route("/cancel/<int:id>")
def cancel(id):
    registration = Registration.query.get_or_404(id)

    db.session.delete(registration)
    db.session.commit()

    return redirect(url_for("main.registrations"))


# Add Sample Events (Run Once)
@main.route("/add_sample")
def add_sample():

    if Event.query.count() == 0:

        event1 = Event(
            title="Python Workshop",
            description="Learn Python from scratch.",
            date="10 July 2026",
            location="Chennai"
        )

        event2 = Event(
            title="AI Seminar",
            description="Introduction to Artificial Intelligence.",
            date="20 July 2026",
            location="Bangalore"
        )

        event3 = Event(
            title="Web Development Bootcamp",
            description="HTML, CSS, Flask and JavaScript.",
            date="30 July 2026",
            location="Hyderabad"
        )

        db.session.add(event1)
        db.session.add(event2)
        db.session.add(event3)
        db.session.commit()

    return redirect(url_for("main.events"))
