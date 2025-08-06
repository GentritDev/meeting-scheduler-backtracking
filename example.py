"""
Example usage of the Meeting Scheduler across Rooms A, B, C,
with  hours (09:00–15:00).


"""

from meeting_scheduler import Meeting, Participant, TimeSlot, MeetingScheduler

#  Define time slots in three rooms
time_slots = [
    # Room A: 09:00–15:00
    TimeSlot("ts1",  "09:00", "Room A"),
    TimeSlot("ts2",  "10:00", "Room A"),
    TimeSlot("ts3",  "11:00", "Room A"),
    TimeSlot("ts4",  "12:00", "Room A"),
    TimeSlot("ts13", "13:00", "Room A"),
    TimeSlot("ts14", "14:00", "Room A"),
    TimeSlot("ts15", "15:00", "Room A"),
    # Room B: 09:00–15:00
    TimeSlot("ts5",  "09:00", "Room B"),
    TimeSlot("ts6",  "10:00", "Room B"),
    TimeSlot("ts7",  "11:00", "Room B"),
    TimeSlot("ts8",  "12:00", "Room B"),
    TimeSlot("ts16", "13:00", "Room B"),
    TimeSlot("ts17", "14:00", "Room B"),
    TimeSlot("ts18", "15:00", "Room B"),
    # Room C: 09:00–15:00
    TimeSlot("ts9",  "09:00", "Room C"),
    TimeSlot("ts10", "10:00", "Room C"),
    TimeSlot("ts11", "11:00", "Room C"),
    TimeSlot("ts12", "12:00", "Room C"),
    TimeSlot("ts19", "13:00", "Room C"),
    TimeSlot("ts20", "14:00", "Room C"),
    TimeSlot("ts21", "15:00", "Room C"),
]

# Define participants and availability for all slots (1–21)
participants = [
    Participant("p1", "Gentrit",   {f"ts{i}": True for i in range(1, 22)}),
    Participant("p2", "Ahmeti",     {f"ts{i}": (i not in (4,8,12,16,20)) for i in range(1,22)}),
    Participant("p3", "Drin", {f"ts{i}": (i >= 3) for i in range(1,22)}),
    Participant("p4", "Prekaj",   {f"ts{i}": (i <= 9 or 13 <= i <= 18) for i in range(1,22)}),
    Participant("p5", "Filan",    {f"ts{i}": (i not in (2,6,10,14,18)) for i in range(1,22)}),
    Participant("p6", "Fisteku",   {f"ts{i}": True for i in range(1,22)}),
]

#  Define meetings
meetings = [
    Meeting("m1", "Standup Team A",       1, ["p1", "p2"]),
    Meeting("m2", "Sprint Planning",      2, ["p2", "p3", "p4"]),
    Meeting("m3", "1:1 with Manager",     1, ["p5"]),
    Meeting("m4", "Candidate Interview",  1, ["p6"]),
    Meeting("m5", "Budget Sync",          1, ["p1", "p4"]),
    Meeting("m6", "Tech Guild Meetup",    2, ["p3", "p5", "p6"]),
    Meeting("m7", "Product Demo",         1, ["p1", "p3", "p6"]),
    Meeting("m8", "Design Review",        1, ["p2", "p4", "p5"]),
]

# Run the scheduler
scheduler = MeetingScheduler(meetings, participants, time_slots)
best = scheduler.schedule()

# Print results
print("Requirements:")
print(f"- {len(meetings)} meetings: {[m.name for m in meetings]}")
print(f"- {len(time_slots)} time slots across rooms A, B, C (09:00–15:00)")
print(f"- {len(participants)} participants with varied availabilities\n")

print("Scheduled Meetings:")
print(scheduler.get_readable_schedule())
print(f"\nTotal scheduled: {len(best)} / {len(meetings)} meetings")