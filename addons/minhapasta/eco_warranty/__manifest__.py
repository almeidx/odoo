{
    "name": "EcoHome - Garantias",
    "version": "1.0",
    "category": "Sales/Warranty",
    "sequence": 100,
    "summary": "Gestão de pedidos de garantia para produtos.",
    "description": "",
    "website": "https://google.pt",
    "depends": [
        "base",
        "product",
        "contacts",
    ],
    "data": [
        "security/ir.model.access.csv",
        "security/eco_warranty_security.xml",
        "views/warranty_request_views.xml",
    ],
    "installable": True,
    "application": True,
}
