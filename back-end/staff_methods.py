from sqlalchemy import and_
from models import Treks
def is_trek_conflicting(route_id,start_date,end_date):
    conflict = Treks.query.filter(
        Treks.route_id == route_id,
        and_(
            Treks.start_date <= end_date,
            Treks.end_date >= start_date
        )
    ).first()
    return conflict is not None