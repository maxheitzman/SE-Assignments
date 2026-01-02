# Assignment 2 - Requirements Verification Checklist

## ✅ Verified Against Assignment Requirements

### II.1. Autogen Part Requirements:

✅ **Use Case Diagram**
- Format: PlantUML (@startuml ... @enduml)
- Actors: Customer, Cinema Manager
- Use Cases: SearchMovie, ViewShowtimes, SelectSeat, HoldSeat, ProcessPayment
- Visualization: Can be viewed at https://editor.plantuml.com/ or https://www.plantuml.com/

✅ **Class Diagram**
- Format: PlantUML
- Classes: Customer, Movie, Theater, Showtime, Seat, Ticket, Payment, System
- Shows: Attributes and relationships (one-to-many, aggregation, composition)

✅ **Sequence Diagram for EACH Use Case**
- Format: PlantUML
- Total: 5 sequence diagrams (one per use case)
- Shows: Successful interaction path between Customer and System

✅ **State Chart Diagram**
- Format: PlantUML
- Object: Seat
- States: Available → On Hold → Booked (and back to Available if payment fails/hold expires)

✅ **Use Case Specifications (Textual)**
- Format matches assignment example EXACTLY:
  - Name
  - Realized User Task
  - Initiating Actor
  - Participating Actors
  - Flow of events:
    * Actors: [steps]
    * System: [steps with [Exception: name] if applicable]
  - Exceptions: [name] [description]
  - Precondition: [condition]
  - Postcondition: [condition]
  - Includes Use Cases: [list or "-"]
  - Used Services: [list]
  - Non-functional Requirements: [list]

✅ **Python Code**
- Implements the Online Movie Ticket Booking System
- Classes: Movie, Theater, Showtime, Seat, Customer, Ticket, Payment, System
- Implements full booking flow: search → view → select → hold → payment
- Handles payment success/failure and seat hold expiration

✅ **Python Execution**
- Code must be executed
- Output MUST show "Max Heitzman" or "Developer: Max Heitzman"
- **CRITICAL: Without name in execution output = 0 marks for item g**

### IV) Deliverable Checklist:

#### Produced by Agent (7 marks):
✅ a. Use case diagram (1 mark)
✅ b. All use case specifications (1 mark) - 5 total
✅ c. Class diagram (1 mark)
✅ d. Sequence diagram for each use case (1 mark) - 5 total
✅ e. State diagram (1 mark)
✅ f. Python code (1 mark)
✅ g. Screenshot of Python execution with name visible (1 mark) - **CRITICAL**

#### Produced Manually (3 marks):
- [ ] a. Justification report (max 1 page) (1 mark) - **YOU DO THIS**
- [ ] b. Refinement of use case diagram (1 mark) - **YOU DO THIS**
- [ ] c. Refinement of class diagram (1 mark) - **YOU DO THIS**

## Configuration Status:

✅ Team configuration updated to match assignment requirements
✅ Diagrammer agent follows exact 5-step order
✅ Use Case Specification format matches example
✅ Coder generates Python with name requirement
✅ Executor executes code and verifies name in output
✅ Max messages: 50 (should be sufficient)
✅ All diagrams in PlantUML format with visualization URLs

## Next Steps:

1. **Re-import team config** in AutoGen Studio (Team Builder → Edit "Movie Ticket Team" → Paste JSON)
2. **Use exact prompt** from COMPLETE_GUIDE.md
3. **Wait for TERMINATE** message (10-15 minutes)
4. **Take screenshots** of all agent-generated deliverables
5. **Manually create** justification report and refined diagrams
6. **Submit** through Canvas

