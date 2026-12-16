from sqlalchemy.orm import Session
from sqlalchemy import select

from models import Website

class WebsiteRepository:
    def __init__(self, db: Session):
        self.db = db
    def create(self, ws: Website):
        self.db.add(ws)
        self.db.commit()
        self.db.refresh(ws)
        return ws
    
    from pagination import pagination
    def get_all(self,page:pagination):
        stmt=(select(Website)
                .order_by(Website.id)
                .offset(page['skip'])
                .limit(page['limit']))
        return self.db.scalars(stmt).all()
      


# from pagination import pagination
# @router.get("/{website_id}")
# def get_all_data(
#     website_id:int,
#     page: dict = Depends(pagination),
#     db: Session = Depends(get_db)):
#     stmt=(
#         select(Event)
#         .where(Event.website_id==website_id)
#         .order_by(Event.id)
#         .offset(page['skip'])
#         .limit(page['limit'])
#     )
    
#     results= db.scalars(stmt).all()
#     return results

      
    def get_by_id(self, website_id: int):
        stmt = select(Website).where(Website.id == website_id)
        return self.db.scalar(stmt)
    
    def update(self, ws: Website, update_data: dict):
        update_data = update_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(ws, field, value)

        self.db.commit()
        self.db.refresh(ws)
        return ws
    
    def delete(self, ws: Website):
        self.db.delete(ws)
        self.db.commit()