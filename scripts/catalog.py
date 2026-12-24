"""Rebuilt twin-tool catalog (2026-12-12). Written from scratch; the 2026-11 Grpo_dpo/catalog.py is gone.

26 tool families in 13 clusters of 2 confusable siblings. Every family has 2 TWINS that differ ONLY in a
fictional brand stem in the name (same suffix, same description, same parameters, same behaviour).
Queries are templated: 6 training templates and 4 held-out evaluation templates per family.
"""
import random

# ---------------------------------------------------------------- slot pools
CITIES = ["Paris", "Tokyo", "Nairobi", "Toronto", "Lima", "Oslo", "Cairo", "Seoul", "Lisbon", "Denver",
          "Mumbai", "Sydney", "Dublin", "Hanoi", "Prague", "Austin", "Bogota", "Vienna", "Manila", "Accra",
          "Chicago", "Madrid", "Jakarta", "Zurich", "Santiago", "Helsinki", "Doha", "Krakow", "Osaka", "Perth"]
UNIT_PAIRS = [("kilometers", "miles"), ("miles", "kilometers"), ("pounds", "kilograms"), ("kilograms", "pounds"),
              ("liters", "gallons"), ("gallons", "liters"), ("feet", "meters"), ("meters", "feet"),
              ("ounces", "grams"), ("grams", "ounces"), ("Celsius", "Fahrenheit"), ("Fahrenheit", "Celsius"),
              ("inches", "centimeters"), ("cups", "milliliters")]
NUMBERS = [2, 3.5, 5, 7, 10, 12, 15, 20, 25, 40, 60, 100, 250]
CURRENCIES = ["USD", "EUR", "JPY", "GBP", "INR", "CAD", "AUD", "CHF", "MXN", "BRL"]
AMOUNTS = [20, 50, 75, 100, 250, 500, 1200, 3000]
TIMES = ["7:00 AM", "9:30 AM", "11:15 AM", "1:00 PM", "3:45 PM", "6:00 PM", "8:30 PM", "10:00 PM"]
FOODS = ["oatmeal", "salmon", "brown rice", "almonds", "banana", "chicken breast", "broccoli", "greek yogurt",
         "lentils", "avocado", "cheddar cheese", "spinach", "sweet potato", "tofu", "quinoa", "peanut butter",
         "apple", "whole wheat bread", "eggs", "black beans"]
GRAMS = [50, 80, 100, 120, 150, 200, 250, 300]
INGREDIENTS = ["chickpeas", "mushrooms", "shrimp", "eggplant", "pork", "zucchini", "coconut milk", "lamb",
               "cauliflower", "feta"]
CUISINES = ["Thai", "Italian", "Mexican", "Indian", "Greek", "Japanese", "Moroccan", "Korean"]
PLACE_TYPES = ["coffee shop", "pharmacy", "gas station", "bookstore", "gym", "bakery", "ATM", "laundromat"]
PLACE_NAMES = ["Blue Door Cafe", "Harbor Grill", "The Green Room", "Luna Bistro", "Old Mill Bakery",
               "Riverside Diner", "Golden Lotus", "Corner Pantry"]
DATES = ["March 3", "April 18", "May 22", "June 9", "July 14", "August 30", "September 5", "October 12",
         "November 21", "December 2"]
TICKERS = ["AAPL", "MSFT", "NVDA", "TSLA", "AMZN", "KO", "JPM", "DIS", "INTC", "PEP"]
COINS = ["Bitcoin", "Ethereum", "Solana", "Cardano", "Dogecoin", "Litecoin"]
FIATS = ["USD", "EUR", "GBP", "JPY"]
PHRASES = ["good morning", "where is the train station", "thank you very much", "how much does this cost",
           "I would like a coffee", "the meeting is cancelled", "see you tomorrow", "please call me back"]
LANGUAGES = ["Spanish", "French", "German", "Japanese", "Italian", "Portuguese", "Korean", "Swahili"]
WORDS = ["ephemeral", "ubiquitous", "serendipity", "laconic", "gregarious", "quixotic", "pragmatic",
         "meticulous", "candid", "resilient"]
EVENTS = ["team standup", "dentist appointment", "project review", "birthday dinner", "yoga class",
          "client call", "book club", "budget meeting"]
TASKS = ["pay the electricity bill", "water the plants", "call mom", "renew my passport", "pick up dry cleaning",
         "submit the report", "buy groceries", "take my medication"]
EMAILS = ["alex@example.com", "jordan@example.com", "sam@example.com", "taylor@example.com",
          "casey@example.com", "morgan@example.com"]
SUBJECTS = ["quarterly report", "weekend plans", "invoice reminder", "project update", "meeting notes",
            "travel itinerary"]
PHONES = ["+1 555 0101", "+1 555 0142", "+1 555 0177", "+1 555 0123", "+1 555 0168", "+1 555 0190"]
SMS = ["running 10 minutes late", "dinner at 7?", "call me when free", "package arrived", "on my way",
       "see you at the gate"]
MOVIES = ["Inception", "The Matrix", "Parasite", "Amelie", "Spirited Away", "Arrival", "Whiplash", "Casablanca"]
ARTISTS = ["Adele", "Coldplay", "Beyonce", "Miles Davis", "Taylor Swift", "Radiohead", "Bob Marley", "Shakira"]
PRINCIPALS = [5000, 8000, 12000, 25000, 150000, 300000]
RATES = [3.5, 4.2, 5.0, 6.1, 7.25]
YEARS = [3, 5, 10, 15, 30]
BILLS = [24.5, 38, 56.75, 89.2, 120, 47.6]
PERCENTS = [15, 18, 20, 22]
MODES = ["driving", "walking", "cycling"]
STATIONS = ["Central Station", "North Park", "Harbor Square", "University Ave", "Market Street", "Riverside"]


def _pick(pool):
    return lambda r: r.choice(pool)


def _distinct_pair(pool, a, b):
    def f(r):
        x, y = r.sample(pool, 2)
        return {a: x, b: y}
    return f


# slot name -> (json type, description, sampler). A sampler returns a value or a dict of several slots.
SLOTS = {
    "city": ("string", "City name", _pick(CITIES)),
    "days": ("integer", "Number of days", lambda r: r.randint(2, 7)),
    "value": ("number", "Quantity to convert", _pick(NUMBERS)),
    "from_unit": ("string", "Source unit", None), "to_unit": ("string", "Target unit", None),
    "amount": ("number", "Amount of money", _pick(AMOUNTS)),
    "from_currency": ("string", "Source currency code", None), "to_currency": ("string", "Target currency code", None),
    "time": ("string", "Clock time", _pick(TIMES)),
    "from_city": ("string", "City of the given time", None), "to_city": ("string", "City to convert to", None),
    "food": ("string", "Food item", _pick(FOODS)),
    "grams": ("integer", "Quantity in grams", _pick(GRAMS)),
    "ingredient": ("string", "Main ingredient", _pick(INGREDIENTS)),
    "cuisine": ("string", "Cuisine style", _pick(CUISINES)),
    "place_type": ("string", "Kind of place", _pick(PLACE_TYPES)),
    "place_name": ("string", "Name of the venue", _pick(PLACE_NAMES)),
    "origin": ("string", "Departure city", None), "destination": ("string", "Arrival city", None),
    "date": ("string", "Calendar date", _pick(DATES)),
    "nights": ("integer", "Number of nights", lambda r: r.randint(1, 6)),
    "ticker": ("string", "Stock ticker symbol", _pick(TICKERS)),
    "coin": ("string", "Cryptocurrency name", _pick(COINS)),
    "fiat": ("string", "Fiat currency code", _pick(FIATS)),
    "text": ("string", "Text to translate", _pick(PHRASES)),
    "language": ("string", "Target language", _pick(LANGUAGES)),
    "word": ("string", "Word to define", _pick(WORDS)),
    "title": ("string", "Event title", _pick(EVENTS)),
    "task": ("string", "What to be reminded about", _pick(TASKS)),
    "recipient": ("string", "Recipient email address", _pick(EMAILS)),
    "subject": ("string", "Email subject", _pick(SUBJECTS)),
    "phone": ("string", "Recipient phone number", _pick(PHONES)),
    "message": ("string", "Message text", _pick(SMS)),
    "movie": ("string", "Movie title", _pick(MOVIES)),
    "artist": ("string", "Artist name", _pick(ARTISTS)),
    "principal": ("number", "Loan principal", _pick(PRINCIPALS)),
    "rate": ("number", "Annual interest rate in percent", _pick(RATES)),
    "years": ("integer", "Loan term in years", _pick(YEARS)),
    "bill": ("number", "Bill total", _pick(BILLS)),
    "percent": ("integer", "Tip percentage", _pick(PERCENTS)),
    "mode": ("string", "Travel mode", _pick(MODES)),
    "station": ("string", "Station name", _pick(STATIONS)),
}
# multi-slot samplers (fill both slots jointly)
JOINT = {
    ("from_unit", "to_unit"): lambda r: dict(zip(("from_unit", "to_unit"), r.choice(UNIT_PAIRS))),
    ("from_currency", "to_currency"): _distinct_pair(CURRENCIES, "from_currency", "to_currency"),
    ("from_city", "to_city"): _distinct_pair(CITIES, "from_city", "to_city"),
    ("origin", "destination"): _distinct_pair(CITIES, "origin", "destination"),
}

# ---------------------------------------------------------------- families
# (cluster, id, suffix, description, slots, train templates (6), eval templates (4))
_F = [
 (0, "current_weather", "weather_now", "Get the current weather conditions (temperature, humidity, wind) for a city.", ["city"],
  ["What's the weather like in {city} right now?", "Is it raining in {city} at the moment?", "Tell me the current temperature in {city}.",
   "How windy is it in {city} now?", "Give me today's current conditions for {city}.", "I'm heading out in {city}; what's the weather right now?"],
  ["Current weather in {city}, please.", "Can you check how hot it is in {city} at this moment?",
   "What are conditions outside in {city} currently?", "Is it cold in {city} right now?"]),
 (0, "weather_forecast", "forecast", "Get a multi-day weather forecast for a city.", ["city", "days"],
  ["What's the forecast for {city} over the next {days} days?", "Will it rain in {city} in the coming {days} days?",
   "Give me a {days}-day forecast for {city}.", "How will the weather be in {city} for the next {days} days?",
   "I'm visiting {city} for {days} days; what weather should I expect?", "Forecast for {city}, {days} days ahead."],
  ["Show the outlook for {city} for {days} days.", "What weather is coming to {city} in the next {days} days?",
   "I need a {days}-day weather prediction for {city}.", "Expected temperatures in {city} over {days} days?"]),
 (1, "unit_convert", "unit_convert", "Convert a quantity between measurement units (length, mass, volume, temperature).",
  ["value", "from_unit", "to_unit"],
  ["Convert {value} {from_unit} to {to_unit}.", "How many {to_unit} is {value} {from_unit}?", "What is {value} {from_unit} in {to_unit}?",
   "I need {value} {from_unit} expressed in {to_unit}.", "Change {value} {from_unit} into {to_unit} for me.",
   "{value} {from_unit} equals how many {to_unit}?"],
  ["Could you turn {value} {from_unit} into {to_unit}?", "Quick conversion: {value} {from_unit} to {to_unit}.",
   "The label says {value} {from_unit}; what's that in {to_unit}?", "Express {value} {from_unit} using {to_unit}."]),
 (1, "currency_convert", "fx_convert", "Convert an amount of money between currencies at the current exchange rate.",
  ["amount", "from_currency", "to_currency"],
  ["Convert {amount} {from_currency} to {to_currency}.", "How much is {amount} {from_currency} in {to_currency}?",
   "What's {amount} {from_currency} worth in {to_currency} today?", "Exchange {amount} {from_currency} into {to_currency}.",
   "I have {amount} {from_currency}; how many {to_currency} is that?", "{amount} {from_currency} to {to_currency} at the current rate?"],
  ["Turn {amount} {from_currency} into {to_currency}.", "What would {amount} {from_currency} get me in {to_currency}?",
   "Currency check: {amount} {from_currency} in {to_currency}.", "Value of {amount} {from_currency} expressed in {to_currency}?"]),
 (2, "timezone_convert", "tz_convert", "Convert a clock time from one city's time zone to another's.", ["time", "from_city", "to_city"],
  ["If it's {time} in {from_city}, what time is it in {to_city}?", "Convert {time} {from_city} time to {to_city} time.",
   "What's {time} in {from_city} in {to_city} local time?", "My meeting is at {time} {from_city} time; when is that in {to_city}?",
   "Translate {time} from {from_city} to the {to_city} time zone.", "{time} in {from_city} corresponds to what time in {to_city}?"],
  ["When it is {time} in {from_city}, what's the clock in {to_city}?", "Shift {time} {from_city} time into {to_city} time.",
   "A call at {time} {from_city} time is when in {to_city}?", "Map {time} in {from_city} onto {to_city}'s time zone."]),
 (2, "world_clock", "clock_now", "Get the current local time in a city.", ["city"],
  ["What time is it right now in {city}?", "Tell me the current local time in {city}.", "Is it morning or night in {city} now?",
   "What's the clock showing in {city} at the moment?", "Current time in {city}?", "I need the local time in {city} right now."],
  ["Check the present time in {city}.", "What hour is it currently in {city}?",
   "Do you know the time in {city} at this moment?", "Local clock in {city}, please."]),
 (3, "nutrition_lookup", "nutrition", "Look up nutrition facts (calories, protein, fat, carbohydrates) for a food and quantity.",
  ["food", "grams"],
  ["How many calories are in {grams} grams of {food}?", "Give me the nutrition facts for {grams} g of {food}.",
   "What's the protein content of {grams} grams of {food}?", "How much fat is in {grams} g of {food}?",
   "Nutritional breakdown for {grams} grams of {food}, please.", "I ate {grams} g of {food}; what are the macros?"],
  ["Calories and macros in {grams} grams of {food}?", "Check the carbs in {grams} g of {food}.",
   "What nutrients does {grams} grams of {food} have?", "Is {grams} g of {food} high in protein? Look up its nutrition."]),
 (3, "recipe_search", "recipes", "Search for recipes by main ingredient and cuisine.", ["ingredient", "cuisine"],
  ["Find me a {cuisine} recipe using {ingredient}.", "What {cuisine} dishes can I make with {ingredient}?",
   "Search for {cuisine} recipes with {ingredient}.", "I have {ingredient}; suggest a {cuisine} recipe.",
   "Give me a {cuisine}-style dish featuring {ingredient}.", "Recipe ideas: {ingredient}, {cuisine} cuisine."],
  ["Any {cuisine} meal ideas built around {ingredient}?", "Look up a {cuisine} recipe that uses {ingredient}.",
   "What could I cook with {ingredient} in a {cuisine} style?", "Show {cuisine} recipes containing {ingredient}."]),
 (4, "nearby_places", "places_near", "Find places of a given type near a city center.", ["place_type", "city"],
  ["Find a {place_type} near downtown {city}.", "Is there a {place_type} close to the center of {city}?",
   "Where's the nearest {place_type} in {city}?", "List {place_type} options near central {city}.",
   "I need a {place_type} in {city}, close by.", "Show me {place_type} locations around {city} city center."],
  ["Locate a {place_type} in central {city}.", "Any {place_type} nearby in {city}?",
   "Help me find the closest {place_type} in {city}.", "Which {place_type} is near the middle of {city}?"]),
 (4, "place_reviews", "reviews", "Get customer reviews and ratings for a named venue in a city.", ["place_name", "city"],
  ["What do people say about {place_name} in {city}?", "Show reviews for {place_name} in {city}.",
   "How is {place_name} in {city} rated?", "Is {place_name} in {city} any good? Check the reviews.",
   "Get the rating of {place_name}, {city}.", "Read me customer feedback on {place_name} in {city}."],
  ["Are the reviews of {place_name} in {city} positive?", "Pull up ratings for {place_name} located in {city}.",
   "What's the reputation of {place_name} in {city}?", "Customer opinions on {place_name} in {city}?"]),
 (5, "flight_search", "flights", "Search for flights between two cities on a date.", ["origin", "destination", "date"],
  ["Find flights from {origin} to {destination} on {date}.", "Are there flights {origin} to {destination} on {date}?",
   "Search airfare from {origin} to {destination} for {date}.", "I need to fly from {origin} to {destination} on {date}.",
   "Show me {date} flights from {origin} to {destination}.", "Book-ready options: {origin} to {destination}, {date}."],
  ["What flights leave {origin} for {destination} on {date}?", "Look up planes from {origin} to {destination} on {date}.",
   "Can I fly {origin} to {destination} on {date}? Find options.", "Air travel {origin} to {destination}, departing {date}?"]),
 (5, "hotel_search", "hotels", "Search for hotels in a city for a check-in date and number of nights.", ["city", "date", "nights"],
  ["Find a hotel in {city} from {date} for {nights} nights.", "Search hotels in {city}, check-in {date}, {nights} nights.",
   "I need a place to stay in {city} on {date} for {nights} nights.", "Show hotel options in {city} starting {date} for {nights} nights.",
   "Any rooms available in {city} from {date}, {nights} nights?", "Look for accommodation in {city}: {date}, {nights} nights."],
  ["Where can I stay in {city} for {nights} nights from {date}?", "Hotels in {city}, arriving {date}, staying {nights} nights?",
   "Get lodging in {city} for {nights} nights beginning {date}.", "Find me a room in {city} on {date} for {nights} nights."]),
 (6, "stock_quote", "stock_quote", "Get the latest share price for a stock ticker.", ["ticker"],
  ["What's the current price of {ticker}?", "Give me a stock quote for {ticker}.", "How is {ticker} trading right now?",
   "Latest share price for {ticker}, please.", "Check {ticker} stock.", "What is {ticker} worth per share today?"],
  ["Quote {ticker} for me.", "Where is {ticker} stock at the moment?",
   "Look up the share price of {ticker}.", "Current market price of {ticker}?"]),
 (6, "crypto_price", "crypto_price", "Get the current price of a cryptocurrency in a fiat currency.", ["coin", "fiat"],
  ["What's the price of {coin} in {fiat}?", "How much is one {coin} worth in {fiat} right now?",
   "Give me the current {coin} price in {fiat}.", "Check {coin} to {fiat}.", "Latest {coin} rate in {fiat}, please.",
   "What does {coin} trade at in {fiat} today?"],
  ["Current value of {coin} in {fiat}?", "Look up {coin} priced in {fiat}.",
   "How many {fiat} for a single {coin}?", "Where is {coin} trading against {fiat}?"]),
 (7, "translate_text", "translate", "Translate a short text into a target language.", ["text", "language"],
  ["Translate '{text}' into {language}.", "How do you say '{text}' in {language}?", "Put '{text}' in {language} for me.",
   "What's '{text}' in {language}?", "I need '{text}' translated to {language}.", "Render '{text}' in {language}."],
  ["Could you give me '{text}' in {language}?", "Say '{text}' in {language}, please.",
   "Convert the phrase '{text}' into {language}.", "{language} translation of '{text}'?"]),
 (7, "define_word", "dictionary", "Get the dictionary definition of an English word.", ["word"],
  ["What does '{word}' mean?", "Define the word {word}.", "Give me the definition of {word}.",
   "What's the meaning of '{word}'?", "Look up {word} in the dictionary.", "I keep seeing '{word}'; what does it mean?"],
  ["Explain the word '{word}'.", "Dictionary entry for {word}, please.",
   "What is meant by '{word}'?", "Can you define '{word}' for me?"]),
 (8, "create_event", "calendar_add", "Add an event to the user's calendar at a date and time.", ["title", "date", "time"],
  ["Add {title} to my calendar on {date} at {time}.", "Schedule {title} for {date} at {time}.",
   "Put a {title} on {date}, {time}, in my calendar.", "Create a calendar event: {title}, {date} at {time}.",
   "Book {title} on my calendar for {date} at {time}.", "Can you calendar {title} at {time} on {date}?"],
  ["Set up {title} in my calendar, {date} {time}.", "Make an event called {title} on {date} at {time}.",
   "Please block {date} at {time} for {title}.", "New calendar entry: {title} on {date}, {time}."]),
 (8, "set_reminder", "reminder", "Set a reminder for a task at a given time today.", ["task", "time"],
  ["Remind me to {task} at {time}.", "Set a reminder at {time} to {task}.", "At {time}, remind me to {task}.",
   "Don't let me forget to {task} at {time}.", "Create a reminder: {task}, {time}.", "Ping me at {time} to {task}."],
  ["I need a nudge at {time} to {task}.", "Reminder for {time}: {task}.",
   "Please alert me at {time} so I {task}.", "Make sure I remember to {task} at {time}."]),
 (9, "send_email", "email_send", "Send an email to a recipient with a subject line.", ["recipient", "subject"],
  ["Email {recipient} about the {subject}.", "Send an email to {recipient} with subject '{subject}'.",
   "Write to {recipient} regarding the {subject}.", "Shoot {recipient} an email about the {subject}.",
   "Compose an email to {recipient}: {subject}.", "Mail {recipient} about our {subject}."],
  ["Drop {recipient} an email on the {subject}.", "Send {recipient} a message by email titled '{subject}'.",
   "Contact {recipient} by email about the {subject}.", "Email the {subject} to {recipient}."]),
 (9, "send_sms", "sms_send", "Send a text message to a phone number.", ["phone", "message"],
  ["Text {phone}: '{message}'.", "Send an SMS to {phone} saying '{message}'.", "Message {phone} '{message}'.",
   "Shoot a text to {phone}: {message}.", "Let {phone} know by text: '{message}'.", "SMS {phone} with '{message}'."],
  ["Send '{message}' as a text to {phone}.", "Can you text {phone} that '{message}'?",
   "Write an SMS to {phone}: {message}.", "Notify {phone} by text message: '{message}'."]),
 (10, "movie_info", "movie_info", "Get details (year, cast, rating, plot) about a movie.", ["movie"],
  ["Tell me about the movie {movie}.", "Who stars in {movie}?", "What's {movie} about?", "When was {movie} released?",
   "Give me the rating and plot of {movie}.", "Look up details for the film {movie}."],
  ["Info on the film {movie}, please.", "What year did {movie} come out, and who's in it?",
   "Summarize the movie {movie}.", "Is {movie} well rated? Get its details."]),
 (10, "music_search", "music", "Search for songs and albums by an artist.", ["artist"],
  ["Find songs by {artist}.", "What albums has {artist} released?", "Show me {artist}'s most popular tracks.",
   "Search music by {artist}.", "List some {artist} songs.", "What are the top hits from {artist}?"],
  ["Look up tracks from {artist}.", "Which records did {artist} put out?",
   "Get me a list of {artist} music.", "Best-known songs by {artist}?"]),
 (11, "loan_payment", "loan_calc", "Compute the monthly payment for a loan given principal, annual rate and term.",
  ["principal", "rate", "years"],
  ["What's the monthly payment on {principal} at {rate}% for {years} years?",
   "Calculate payments for a {principal} loan, {rate}% interest, {years} years.",
   "If I borrow {principal} at {rate}% over {years} years, what do I pay monthly?",
   "Monthly installment for {principal}, {rate} percent, {years}-year term?",
   "Work out the loan payment: {principal} principal, {rate}% rate, {years} years.",
   "How much per month to repay {principal} at {rate}% in {years} years?"],
  ["Estimate monthly cost of a {principal} loan at {rate}% for {years} years.",
   "Loan of {principal}, {rate}% APR, {years} years: monthly payment?",
   "What would I owe each month on {principal} borrowed at {rate}% for {years} years?",
   "Compute the repayment per month: {principal}, {rate}%, {years} years."]),
 (11, "tip_calculator", "tip_calc", "Compute the tip and total for a restaurant bill.", ["bill", "percent"],
  ["What's a {percent}% tip on {bill}?", "Calculate the tip for a {bill} bill at {percent} percent.",
   "How much should I tip on {bill} at {percent}%?", "Bill is {bill}; add {percent}% tip. What's the total?",
   "Work out a {percent} percent tip on {bill}.", "Tip at {percent}% for a {bill} check?"],
  ["Figure the {percent}% gratuity on {bill}.", "Total with a {percent}% tip on a {bill} bill?",
   "How big is a {percent} percent tip on {bill}?", "Add {percent}% tip to {bill} for me."]),
 (12, "route_directions", "directions", "Get directions between two cities by a travel mode.", ["origin", "destination", "mode"],
  ["How do I get from {origin} to {destination} by {mode}?", "Directions from {origin} to {destination}, {mode}.",
   "Give me a {mode} route from {origin} to {destination}.", "What's the best {mode} route {origin} to {destination}?",
   "Navigate me from {origin} to {destination} by {mode}.", "Route {origin} to {destination}, travelling by {mode}."],
  ["Plan a {mode} trip from {origin} to {destination}.", "Show the way from {origin} to {destination} by {mode}.",
   "Which way should I go, {origin} to {destination}, {mode}?", "Get me {mode} directions {origin} to {destination}."]),
 (12, "transit_times", "transit", "Get upcoming public transit departures from a station in a city.", ["station", "city"],
  ["When's the next train from {station} in {city}?", "Show departures from {station}, {city}.",
   "What buses leave {station} in {city} soon?", "Next transit departures at {station} in {city}?",
   "Give me the timetable for {station} in {city}.", "I'm at {station} in {city}; when does the next ride leave?"],
  ["Upcoming departures from {station} in {city}?", "Check transit times at {station}, {city}.",
   "What's leaving {station} in {city} next?", "Live departure board for {station} in {city}, please."]),
]

# Fictional brand stems: none is a real product name to our knowledge; pairs are fixed by family index.
# Order chosen so both twins of every family have the same Qwen2.5 token count for ' "NAME"' (checked in validate_data.py).
STEMS = [
    'zorbit', 'quenta', 'kelvra', 'vexoro', 'lumari', 'tavisk', 'drevon', 'sorvik', 'pelmar', 'mirasc',
    'fintor', 'gavrel', 'nubela', 'corvax', 'zanvel', 'holtek', 'brinel', 'talvor', 'wespin', 'kivrel',
    'ordana', 'plexor', 'yandor', 'jurnix', 'ostrel', 'selvar', 'trevin', 'ruvost', 'amblec', 'deskar',
    'lonvex', 'fiorel', 'grevan', 'hulmor', 'ispran', 'joltar', 'karnis', 'lirvan', 'mosket', 'nalvor',
    'obrint', 'pristo', 'qarvel', 'sundor', 'rostik', 'arkton', 'ulmara', 'vintor', 'wexlan', 'yolvar',
    'zebrin', 'tirvel',
]

FAMILIES = []
for i, (cl, fid, suffix, desc, slots, tr, ev) in enumerate(_F):
    assert len(tr) == 6 and len(ev) == 4, fid
    twins = [f"{STEMS[2 * i]}_{suffix}", f"{STEMS[2 * i + 1]}_{suffix}"]
    FAMILIES.append(dict(id=fid, cluster=cl, desc=desc, slots=slots, train=tr, eval=ev, twins=twins))
FAM = {f["id"]: f for f in FAMILIES}
TWIN_OWNER = {t: f["id"] for f in FAMILIES for t in f["twins"]}


def sibling(fid):
    c = FAM[fid]["cluster"]
    return next(f["id"] for f in FAMILIES if f["cluster"] == c and f["id"] != fid)


def fill(fid, rng):
    slots = FAM[fid]["slots"]
    vals, done = {}, set()
    for keys, fn in JOINT.items():
        if keys[0] in slots:
            vals.update(fn(rng)); done.update(keys)
    for s in slots:
        if s not in done:
            vals[s] = SLOTS[s][2](rng)
    return vals


def tool_schema(name):
    f = FAM[TWIN_OWNER[name]]
    props = {s: {"type": SLOTS[s][0], "description": SLOTS[s][1]} for s in f["slots"]}
    return {"type": "function", "function": {"name": name, "description": f["desc"],
            "parameters": {"type": "object", "properties": props, "required": list(f["slots"])}}}


def _check():
    assert len(FAMILIES) == 26 and len(set(TWIN_OWNER)) == 52
    for f in FAMILIES:
        assert sibling(f["id"]) != f["id"]
        r = random.Random(0)
        for t in f["train"] + f["eval"]:
            t.format(**fill(f["id"], r))
        assert not set(f["train"]) & set(f["eval"])
    return True


if __name__ == "__main__":
    print("catalog ok:", _check(), len(FAMILIES), "families")
