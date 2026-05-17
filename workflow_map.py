workflow_map = [

    {
        "workflow": "appointment retrieval",

        "aliases": [
            "appointment retrieval",
            "appointments",
            "view appointments",
            "get appointments",
            "appointment view"
        ],

        "frontend_component": "AppointmentViewComponent.getAllAppointment()",
        "frontend_service": "SchedulerService.getAllAppointments()",

        "frontend_repo": "Scheduler-UI",

        "endpoint": "environment.getAllAppointmentUrl",

        "backend_repo": "Scheduler-API",
        "backend_controller": "SchedulingController",

        "service_layer": "SchedulingService.fetchAllAvailability()",

        "description": "Retrieves scheduled appointments and availability data for specialists.",

        "flow": [
            "User opens AppointmentViewComponent",
            "AppointmentViewComponent.getAllAppointment() prepares appointment request",
            "SchedulerService.getAllAppointments() sends HTTP request",
            "Backend scheduling endpoint receives request",
            "SchedulingService processes appointment retrieval logic",
            "Appointment and specialist availability data are returned to frontend"
        ]
    },

    {
        "workflow": "slot booking",

        "aliases": [
            "slot booking",
            "book slot",
            "appointment booking",
            "book appointment",
            "schedule slot"
        ],

        "frontend_component": "AppointmentViewComponent",
        "frontend_service": "SchedulerService",

        "frontend_repo": "Scheduler-UI",

        "endpoint": "/schedule/bookSlot",

        "backend_repo": "Scheduler-API",
        "backend_controller": "SchedulingController.bookSlot()",

        "service_layer": "SchedulingService.bookSlot()",

        "description": "Books available specialist slots for appointments.",

        "flow": [
            "Frontend scheduling workflow prepares specialist booking request",
            "SchedulerService sends slot booking request",
            "Request reaches /schedule/bookSlot endpoint",
            "SchedulingController.bookSlot() validates booking request",
            "SchedulingService.bookSlot() processes booking logic",
            "Booked slot details are returned to frontend"
        ]
    },

    {
        "workflow": "specialist availability",

        "aliases": [
            "specialist availability",
            "doctor availability",
            "availability management",
            "mark availability"
        ],

        "frontend_component": "Scheduler UI",
        "frontend_service": "SchedulerService.markAvailability()",

        "frontend_repo": "Scheduler-UI",

        "endpoint": "/schedule/markavailability",

        "backend_repo": "Scheduler-API",
        "backend_controller": "SchedulingController.markavailability()",

        "service_layer": "SchedulingService.markAvailability()",

        "description": "Manages specialist availability scheduling workflows.",

        "flow": [
            "Frontend triggers specialist availability update",
            "SchedulerService.markAvailability() sends availability data",
            "Request reaches /schedule/markavailability endpoint",
            "SchedulingController.markavailability() validates request",
            "SchedulingService processes specialist schedule updates",
            "Updated availability is persisted and returned"
        ]
    },

    {
        "workflow": "appointment cancellation",

        "aliases": [
            "cancel appointment",
            "cancel booking",
            "cancel tc request",
            "appointment cancellation"
        ],

        "frontend_component": "AppointmentViewComponent.cancelTCRequest()",
        "frontend_service": "SchedulerService.cancelBeneficiaryTCRequest()",

        "frontend_repo": "Scheduler-UI",

        "endpoint": "environment.cancelBeneficiaryTCRequestUrl",

        "backend_repo": "Scheduler-API",
        "backend_controller": "SchedulingController.cancelBookedSlot()",

        "service_layer": "SchedulingService.bookSlot(..., 'C')",

        "description": "Handles cancellation of booked specialist appointment slots.",

        "flow": [
            "User initiates appointment cancellation",
            "AppointmentViewComponent.cancelTCRequest() prepares cancellation payload",
            "SchedulerService.cancelBeneficiaryTCRequest() sends request",
            "Backend cancellation endpoint receives request",
            "SchedulingService processes cancellation logic",
            "Updated slot availability is returned"
        ]
    }
    
]