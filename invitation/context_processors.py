from invitation.context import PROGRAM_EVENTS


def program_events(request):
    return {'events':PROGRAM_EVENTS}