from odoo import models, fields

class RentalProperty(models.Model):
    _inherit = 'product.template'

    guest_capacity = fields.Integer(string='Guest Capacity')
    number_of_beds = fields.Integer(string='Number of Beds')
    number_of_bedrooms = fields.Integer(string='Number of Bedrooms')
    number_of_bathrooms = fields.Integer(string='Number of Bathrooms')

    street = fields.Char(string='Street')
    street_number = fields.Char(string='Street Number')
    city = fields.Char(string='City')
    postal_code = fields.Char(string='Postal Code')

    ac = fields.Boolean(string='Air Conditioning')
    terrace = fields.Boolean(string='Terrace')
    garden = fields.Boolean(string='Garden')
    swimming_pool = fields.Boolean(string='Swimming Pool')
    jacuzzi = fields.Boolean(string='Jacuzzi')
    ev_charging_station = fields.Boolean(string='EV Charging Station')
    indoor_fire_place = fields.Boolean(string='Fireplace')
    outdoor_fire_place = fields.Boolean(string='Outdoor Fireplace')
    workspace = fields.Boolean(string='Work Space')
    fitness_room = fields.Boolean(string='Fitness Room')

    toilet_grab_rails = fields.Boolean(string='Toilet Grab Rails')
    shower_grab_rails = fields.Boolean(string='Shower Grab Rails')
    shower_without_step = fields.Boolean(string='Shower Without Step')
    shower_chair = fields.Boolean(string='Shower Chair')
    bedroom_without_step = fields.Boolean(string='Bedroom Without Step')
    large_doorways = fields.Boolean(string='Large Doorways')
    wheelchair_accessible = fields.Boolean(string='Wheelchair Accessible')

