#!/usr/bin/env python
# coding: utf-8

# # PHASE 1: CLASS CREATION

# In[1]:


# Attendee creation
class Attendee:
    #Class Attribute
    total_registered = 0

    def __init__(self, name, email, phone, ticket_type):
        self.name = name
        self.email = email
        self.phone = phone
        self.ticket_type = ticket_type

        #Total registered attendees increment
        Attendee.total_registered += 1

    def __str__(self):
        return f"{self.name} ({self.email}) — {self.ticket_type}"

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "ticket_type": self.ticket_type
        }



# In[2]:


class Session:
    def __init__(self, title, speaker, capacity):
        self.title = title
        self.speaker = speaker
        self.capacity = capacity
        self.attendees = []

    def __str__(self):
        return (
            f"{self.title} by {self.speaker} — "
            f"{len(self.attendees)}/{self.capacity} seats taken"
        )

    def is_full(self):
        return len(self.attendees) >= self.capacity

    def available_seats(self):
        return self.capacity - len(self.attendees)

    def add_attendee(self, attendee):
        # Check for duplicate registration
        if attendee.email in self.attendees:
            print("Registration failed: Attendee is already signed up.")
            return False

        # Check session capacity
        if self.is_full():
            print("Registration failed: Session is full.")
            return False

        # Add attendee's email
        self.attendees.append(attendee.email)
        print(f"{attendee.name} successfully registered for {self.title}.")
        return True

    def remove_attendee(self, email):
        if email in self.attendees:
            self.attendees.remove(email)
            return True

        return False


# In[3]:


attendee1 = Attendee(
    "Amara Okafor",
    "amara@email.com",
    "08012345678",
    "VIP"
)

session1 = Session(
    "Intro to AI",
    "Dr. Bello",
    30
)

print(attendee1)
print(attendee1.to_dict())

print(session1)
print("Available seats:", session1.available_seats())

session1.add_attendee(attendee1)

print(session1)


# # PHASE 2 REGISTRATION FUNCTIONS

# Phase 2 — Registration Functions
# Write functions that operate on two dictionaries: attendees (email → Attendee) and sessions (title → Session).
# 1. register_attendee(attendees) — collects name, email, phone, and ticket type via input(), creates an Attendee, and adds it to the dict. Rejects duplicate emails.
# 2. sign_up_for_session(attendees, sessions) — asks for an email and a session title, then signs the attendee up using add_attendee().
# 3. search_attendee(attendees, query) — searches by name or email using partial match (case-insensitive). Returns a list of matching Attendee objects.
# 4. find_attendee_sessions(sessions, email) — returns a list of session titles the attendee is signed up for.
# 5. 

# In[ ]:


attendees = {}  # Stores attendees using email as the key
sessions = {}   # Stores sessions using title as the key


# ## Register Attendee

# In[ ]:





# In[11]:


# 1) REGISTER ATTENDEE

def register_attendees(attendees):
   
    name = input("Please enter your name ")
    
    email = input("Please enter your email")
    
    #Check if email is registered
    if email in attendees:
        print("This email is already registered")
        return False
        
    phone = input("Please enter your phone_number")

    
    ticket_type = input("Please input your ticket type: VIP/ Regular").strip().lower()

    #Validate ticket type
    if ticket_type not in ["regular", "vip"]:
        print("Invalid ticket type: please select either Regular or VIP")
        return False

    # Format ticket type
    if ticket_type == "vip":
        ticket_type = "VIP"
    else:
        ticket_type = "Regular"

    attendee = Attendee(name, email, phone, ticket_type)

    attendees[email] = attendee

    print(f"{name} has been successfully registered!")

    return True 

    


# In[18]:


# Checking if the attendee fuction works
attendees = {}
register_attendees(attendees)
register_attendees(attendees)


# In[19]:


print("Total registered attendees:", len(attendees))


# ## Register Session
# 

# In[25]:


def sign_up_for_session(attendees, sessions):
    email = input("Please enter your email address").strip().lower()

#Check if attendee exist
    if email not in attendees:
        print("Attendee not found. Please register first")
        return False

    session_title = input("Enter the session title: ").strip()

     # Check whether session exists
    if session_title not in sessions:
        print("Session not found.")
        return False

     # Retrieve the attendee and session objects
    attendee = attendees[email]
    session = sessions[session_title]

    # Register attendee for the session
    return session.add_attendee(attendee)
    


# ## Search for attendees
# 
#    

# In[26]:


def search_attendee(attendees, query):
    matches = []

    query = query.lower()

    for attendee in attendees.values():
        if query in attendee.name.lower() or query in attendee.email.lower():
            matches.append(attendee)

    return matches


# ## Find attendee session

# In[27]:


def find_attendee_sessions(sessions, email):
    registered_sessions = []

    email = email.strip().lower()

    for session in sessions.values():
        if email in session.attendees:
            registered_sessions.append(session.title)

    return registered_sessions


# ## Test all functions

# In[28]:


attendees = {}
sessions = {}

sessions["Introduction to AI"] = Session("Introduction to AI", "Dr. Bello", 30)
sessions["Data Science"] = Session("Data Science", "Mrs. Ade", 25)
sessions["Python Programming"] = Session("Python Programming", "Mr. James", 20)


# In[32]:


# Register attendees
register_attendees(attendees)
register_attendees(attendees)

# Check total attendees
print("Total attendees:", len(attendees))

# Sign up for a session
sign_up_for_session(attendees, sessions)

# Search for an attendee
results = search_attendee(attendees, "name_intended")

for attendee in results:
    print(attendee)

# Find an attendee's sessions
print(find_attendee_sessions(sessions, "email_intended"))


# # PHASE 3 REPORT AND MENU

# In[33]:


import csv 


# In[34]:


# Save attendees
def save_attendees(attendees, filename='attendees.csv'):
    fieldnames = ["name", "email", "phone", "ticket_type"]

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for attendee in attendees.values():
            writer.writerow(attendee.to_dict())

    print("Attendees saved successfully!")


# In[35]:


def load_attendees(filename='attendees.csv'):
    attendees = {}

    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                attendee = Attendee(
                    row["name"],
                    row["email"],
                    row["phone"],
                    row["ticket_type"]
                )

                attendees[attendee.email] = attendee

        print("Attendees loaded successfully!")

    except FileNotFoundError:
        print("No saved attendee file found. Starting with an empty list.")

    return attendees


# In[36]:


def event_summary(sessions, attendees):
    print("\n========== EVENT SUMMARY ==========")

    total_signups = 0

    for session in sessions.values():
        enrolment = len(session.attendees)
        total_signups += enrolment

        status = " [FULL]" if session.is_full() else ""

        print(
            f"{session.title} | "
            f"Speaker: {session.speaker} | "
            f"{enrolment}/{session.capacity} seats"
            f"{status}"
        )

    # Count VIP attendees
    vip_count = sum(
        1 for attendee in attendees.values()
        if attendee.ticket_type.upper() == "VIP"
    )

    print("\n---------- EVENT STATISTICS ----------")
    print(f"Total registered attendees: {len(attendees)}")
    print(f"Total session sign-ups: {total_signups}")
    print(f"VIP attendees: {vip_count}")
    print("======================================")


# In[37]:


def main():

    # Create at least three sessions
    sessions = {
        "Introduction to AI": Session(
            "Introduction to AI", "Dr. Bello", 30
        ),

        "Data Science": Session(
            "Data Science", "Mrs. Ade", 25
        ),

        "Python Programming": Session(
            "Python Programming", "Mr. James", 20
        )
    }

    # Load previously registered attendees
    attendees = load_attendees()

    while True:
        print("\n========== LAGOS TECH WEEK ==========")
        print("1. Register Attendee")
        print("2. Sign Up for Session")
        print("3. Search Attendee")
        print("4. Event Summary")
        print("5. Save & Exit")

        try:
            choice = int(input("Enter your choice (1-5): "))

            if choice == 1:
                register_attendee(attendees)

            elif choice == 2:
                sign_up_for_session(attendees, sessions)

            elif choice == 3:
                query = input("Enter attendee name or email: ")
                results = search_attendee(attendees, query)

                if results:
                    print("\nSearch Results:")
                    for attendee in results:
                        print(attendee)
                else:
                    print("No matching attendee found.")

            elif choice == 4:
                event_summary(sessions, attendees)

            elif choice == 5:
                save_attendees(attendees)
                print("Thank you for using Lagos Tech Week Registration System!")
                break

            else:
                print("Invalid choice. Please select a number from 1 to 5.")

        except ValueError:
            print("Invalid input. Please enter a number between 1 and 5.")


# In[38]:





# In[ ]:



