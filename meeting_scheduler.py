"""
This is the second part, that is, the code part of the Meeting Scheduling Problem solved with the backtracking algorithm.
"""
from typing import List, Dict

class Meeting:
    "Represents a meeting to be scheduled."
    def __init__(self, id:str, name: str, duration: int,required_participants: List[str]):
        self.id = id
        self.name = name
        self.duration = duration
        self.required_participants = required_participants

    def is_available(self, time_slot_id: str) -> bool:
        return self.availability.get(time_slot_id,False)

class Participant:
    """ Represents a participant in meetings. """
    def __init__(self, id: str,name:str, availability: Dict[str,bool]):
        self.id = id
        self.name = name
        self.availability = availability

    def is_available(self, time_slot_id: str) -> bool:
        return self.availability.get(time_slot_id, False)

class TimeSlot:
    """ Represents a time slot for scheduling """
    def __init__(self, id: str, start_time:str, location: str = ""):
        self.id = id
        self.start_time = start_time # format "HH:MM"
        self.location = location #  `e.g. "Room A"



class MeetingScheduler:
    """ Main class for solving this MSP problem using backtracking algorithm. """
    def __init__(self,
                 meetings: List[Meeting],
                 participants:List[Participant],
                 time_slots: List[TimeSlot]
                 ):
        self.meetings = meetings
        self.participants = {p.id: p for p in participants}
        # Sort time_slots by (hour, room) so we explore all rooms at each time
        self.time_slots = sorted(
            time_slots,
            key=lambda ts: (int(ts.start_time.split(":")[0]), ts.location)

        )

        # Map slot_id -> hour integer for overlap checks
        self.slot_hour : Dict[str, int] = {
            ts.id: int(ts.start_time.split(":")[0]) for ts in self.time_slots
        }

        # Group slots by room and sort for consecutive-slot logic
        self.room_slots: Dict[str, List[TimeSlot]] = {}
        for ts in self.time_slots:
            self.room_slots.setdefault(ts.location, []).append(ts)
        for slots in self.room_slots.values():
            slots.sort(key=lambda x: self.slot_hour[x.id])

        self.current_schedule: Dict[str, str] = {}
        self.best_schedule: Dict[str,str] = {}
        self.best_score = -1

    def is_valid_assignment(self, meeting: Meeting, ts_id: str) -> bool :
        """ Check whether meeting can be placed starting at 'ts_id' """
        #Find timeslot object
        ts = next((t for t in self.time_slots if t.id == ts_id), None)
        if not ts:
            return  False
        room = ts.location

        # Check room has enough consecutive slots
        slots = self.room_slots[room]
        try:
            idx = next(i for i, s in enumerate(slots) if s.id == ts_id)
        except StopIteration:
            return False
        if idx + meeting.duration > len(slots):
            return False

        #check participant availability on each sub-slot
        for pid in meeting.required_participants:
            part = self.participants.get(pid)
            if not part:
                return False
            for d in range(meeting.duration):
                if not part.is_available(slots[idx + d].id):
                    return False

        # Check no time-overlap in same room
        start = self.slot_hour[ts_id]
        end= start + meeting.duration
        for other_mid, other_ts_id in self.current_schedule.items():
            other_ts = next(t for t in self.time_slots if t.id == other_ts_id)
            # only conflict if same room
            if other_ts.location == room:
                o_start = self.slot_hour[other_ts_id]
                o_end = o_start + next(
                    m.duration for m in self.meetings if m.id == other_mid
                )
                if max(start, o_start) < min(end, o_end):
                    return False

        # Check no participant-time overlap with other meeting
        for other_mid, other_ts_id in self.current_schedule.items():
            other_meeting = next(m for m in self.meetings if m.id == other_mid)
            o_start = self.slot_hour[other_ts_id]
            o_end = o_start + other_meeting.duration
            if max(start, o_start) < min(end, o_end):
                # share a participant?
                if set(meeting.required_participants) & set(other_meeting.required_participants):
                    return False

        return True

    def calculate_score(self, sched: Dict[str, str]) -> int:
               """ Score = number of meetings scheduled. """
               return len(sched)

    def ordered_meetings(self) -> List[int]:
      """ Return list of meeting indices sorted most constrained first."""
      return  sorted(
                range(len(self.meetings)),
                key=lambda i: ( -len(self.meetings[i].required_participants),
                                -self.meetings[i].duration))

    def backtrack(self, remaining: List[int]):
            # Update best partial solution
            score = self.calculate_score(self.current_schedule)
            if score > self.best_score:
                self.best_score = score
                self.best_schedule = self.current_schedule.copy()

            if not remaining:
                return

            m_idx= remaining[0]
            rest = remaining[1:]
            meeting = self.meetings[m_idx]
            for ts in self.time_slots:
                if self.is_valid_assignment(meeting, ts.id):
                    self.current_schedule[meeting.id] = ts.id
                    self.backtrack(rest)
                    del self.current_schedule[meeting.id]

    def schedule(self) -> Dict[str,str]:
        """ Run backtracking to find the best schedule."""
        self.current_schedule.clear()
        self.best_schedule.clear()
        self.best_score = -1
        self.backtrack(self.ordered_meetings())
        return self.best_schedule

    def get_readable_schedule(self) -> str:
                """Return the best schedule formatted for output."""
                if not self.best_schedule:
                    return "No valid schedule found."
                lines = ["Meeting Schedule:", "----------------"]

                # sort by start time
                def start_key(item):
                    ts_id = item[1]
                    return (self.slot_hour[ts_id], next(
                        t.location for t in self.time_slots if t.id == ts_id
                    ))

                for mid, ts_id in sorted(self.best_schedule.items(), key=start_key):
                    m = next(m for m in self.meetings if m.id == mid)
                    ts = next(t for t in self.time_slots if t.id == ts_id)
                    start = self.slot_hour[ts_id]
                    end = start + m.duration
                    names = [self.participants[pid].name for pid in m.required_participants]
                    lines.append(f"{m.name}: {ts.start_time} - {end}:00 ({ts.location})")
                    lines.append(f"  Participants: {', '.join(names)}")
                return "\n".join(lines)