{
    "name": "EcoHome - Pedidos de Assistência",
    "version": "1.0",
    "category": "Services/Maintenance",
    "sequence": 101,
    "summary": "Registo de pedidos de assistência técnica e instalação.",
    "description": "",
    "website": "https://google.pt",
    "depends": [
        "base",
        "contacts",
        "hr",
    ],
    "data": [
        "security/ir.model.access.csv",
        "security/eco_service_request_security.xml",
        "views/service_request_views.xml",
    ],
    "installable": True,
    "application": True,
}
