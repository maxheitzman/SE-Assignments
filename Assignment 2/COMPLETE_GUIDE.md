# Assignment 2 - Complete Guide

## Setup (One Time)

1. Run setup: `./setup.sh`
2. Start AutoGen Studio: `./start_autogenstudio.sh`
3. Open: http://127.0.0.1:8081

## Import Team Configuration

1. In AutoGen Studio → **Team Builder**
2. Click **"+ New Team"**
3. Toggle to **"View JSON"** mode
4. Open `movie_ticket_team_simple.json`
5. Copy ALL contents → Paste → Save as **"Movie Ticket Team"**

## Run the Agent Team

### Step 1: Create Session
1. Go to **Playground**
2. Click **"+ New Session"**
3. Select **"Movie Ticket Team"**

### Step 2: Enter Prompt
Copy and paste this EXACT prompt (matches assignment requirements):

```
Scenario: Online Movie Ticket Booking System

The System Goal. The goal is to design the core functionality of a simplified, online system that allows a Customer to book a single ticket for a movie shown at a specific Theater/Cinema.

Scenario Description. A new, small cinema chain needs a basic web application to sell tickets online.

1. Customer Interaction: A Customer must first Search for a movie by title.
2. Viewing Showtimes: The system displays the available Showtimes (which are unique combinations of a Movie, a Theater, and a time slot).
3. Selecting and Holding a Seat: The Customer selects a specific Showtime and then chooses One Available Seat. The system puts the selected seat on a temporary hold for a limited time (e.g., 5 minutes) to prevent other users from booking it.
4. Payment and Confirmation: The Customer proceeds to Payment.
   o If the payment is successful, the seat hold is removed, the seat status is changed to Booked, a Ticket object is generated, and a confirmation is sent to the customer.
   o If the payment fails or the customer takes too long (the hold expires), the seat hold is released, the seat status reverts to Available, and the customer must start the booking process again.
5. Admin Role (Out of Scope but necessary for context): A Cinema Manager (an administrative role) uses the system to create new Showtimes and update Movie details. However, students should focus their diagrams primarily on the Customer's booking process.

Diagram Requirements. Students should create diagrams based on the Customer's core booking process (Steps 1-4).
1. Use Case Diagram.
2. Class Diagram: Identify the main structural elements (classes). Show their attributes and the relationships (e.g., one-to-many, aggregation) between them.
3. Sequence Diagram: Illustrate the successful path for each use case, specifically focusing on the interaction between the actors and the key system components during the selection and payment process.
4. State Chart Diagram: Model the lifecycle of an object (e.g., Seat object) as it goes through the booking process (e.g., Available → On Hold → Booked or Available). This is a great way to show the logic driven by the payment success/failure and the hold expiration.

Expected Tasks:
1. Generate a use case diagram, a class diagram, a sequence diagram for each use case, and a state diagram for a given object. The output should be a visualization code generated in the format of PlantUML. The generated code/diagrams then can be visualized through online tools such as https://editor.plantuml.com/ or https://www.planttext.com/

2. Then provide textual specification of each use cases in the usecase diagram. The output must follow this EXACT format (matching the assignment example):
   - Name
   - Realized User Task
   - Initiating Actor
   - Participating Actors
   - Flow of events:
     * Actors: [detailed steps from actor perspective]
     * System: [detailed system actions, with [Exception: name] if applicable]
   - Exceptions: [name] [detailed exception handling description]
   - Precondition: [what must be true before use case starts]
   - Postcondition: [what is true after use case completes]
   - Includes Use Cases: [list or "-" if none]
   - Used Services: [list of services]
   - Non-functional Requirements: [list like Response Time, Security, etc.]

3. Then generate a python code implementing this application. The code must display "Developer: Max Heitzman" when executed.
```

4. Click **Send**
5. **Wait 10-15 minutes** - Look for **TERMINATE** message (NOT earlier!)

## Screenshots Required

### Agent-Generated (7 marks):
- [ ] Use Case Diagram (code or rendered image)
- [ ] Use Case Specifications (all of them)
- [ ] Class Diagram (code or rendered image)
- [ ] Sequence Diagram: SearchMovie
- [ ] Sequence Diagram: ViewShowtimes
- [ ] Sequence Diagram: SelectSeat
- [ ] Sequence Diagram: HoldSeat
- [ ] Sequence Diagram: ProcessPayment
- [ ] State Chart Diagram (code or rendered image)
- [ ] Python Code (complete code)
- [ ] Python Execution Output (**MUST show "Max Heitzman" or "Developer: Max Heitzman"** - CRITICAL! Without this, you get 0 marks for item g!)

### Manual Work (3 marks):
- [ ] Justification Report (max 1 page)
- [ ] Refined Use Case Diagram
- [ ] Refined Class Diagram

## Visualize Diagrams

1. Copy PlantUML code from agent output
2. Go to https://www.plantuml.com/
3. Paste code → Get URL or view diagram
4. **📸 TAKE SCREENSHOT** of rendered diagram

## Troubleshooting

**Executor didn't run code?**
- Re-import the team config (I fixed it)
- Try again - Executor should now actually execute

**Missing diagrams?**
- Agent hit message limit too early
- Re-run with same prompt
- Should generate all diagrams this time

**No output with your name?**
- Check Python code includes print("Developer: Max Heitzman")
- If not, manually edit and re-run
