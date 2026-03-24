# type: ignore
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from dependencies import get_session, check_token
from schemas import OrderSchema, ItemSchema, OrderResponseSchema
from models import Order, User, ItemOrder
from typing import List

order_router = APIRouter(prefix='/orders', tags=['Orders'],
                         dependencies=[Depends(check_token)])


@order_router.get('')
async def orders():
    '''
    List orders
    '''
    return {"item": "order"}


@order_router.post('/order')
async def create_order(order_schema: OrderSchema,
                       session: Session = Depends(get_session),
                       user: User = Depends(check_token)):

    new_order = Order(user=order_schema.user)
    if not user.id == order_schema.user:  # type: ignore
        raise HTTPException(status_code=403,
                            detail="Not authorized")
    session.add(new_order)
    session.commit()
    return {"message":
            f"New order created succesfuly. Order ID: {new_order.id}"}


@order_router.post("/order/cancel/{order_id}")
async def cancel_order(order_id: int,
                       session: Session = Depends(get_session),
                       user: User = Depends(check_token)):

    order = session.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Not found")

    if not user.admin and user.id != order.user:  # type: ignore
        raise HTTPException(status_code=403,
                            detail="Not authorized")

    if user.active is False:
        raise HTTPException(status_code=403,
                            detail="Not authorized")

    order.status = "CANCELLED"
    session.commit()
    return {"message": f"Order {order.id} cancelled successfully",
            "order": order}


@order_router.post("/order/delivery/{order_id}")
async def deliver_order(order_id: int,
                        session: Session = Depends(get_session),
                        user: User = Depends(check_token)):
    order = session.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Not found")

    if not user.admin and user.id != order.user:  # type: ignore
        raise HTTPException(status_code=403,
                            detail="Not authorized")

    order.status = "DELIVERED"
    session.commit()
    return {"message": f"Order {order_id} marked as delivered successfully",
            "order": order.id}


@order_router.get("/order/listorders", response_model=List[OrderResponseSchema])
async def list_orders(session: Session = Depends(get_session),
                      user: User = Depends(check_token)):
    if user.admin:
        orders = session.query(Order).all()

    else:
        orders = session.query(Order).filter(Order.user == user.id).all()

    if not orders:
        raise HTTPException(status_code=404, detail="Not found")

    return orders


@order_router.get("/order/listorder/{order_id}")
async def list_order(order_id: int, session: Session = Depends(get_session),
                     user: User = Depends(check_token)):

    order = session.query(Order).filter(Order.id == order_id).first()

    if not user.admin and user.id != order.user:  # type: ignore
        raise HTTPException(status_code=403,
                            detail="Not authorized")

    return {"order_status": order.status,
            "order_price": order.price,
            "order_items": order.items}


@order_router.post("/order/additem/{order_id}")
async def add_item(order_id: int,
                   item_schema: ItemSchema, user: User = Depends(check_token),
                   session: Session = Depends(get_session)):

    order = session.query(Order).filter(
        Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Not found")

    if order.user != user.id and not user.admin:  # type: ignore
        raise HTTPException(status_code=403,
                            detail="Not authorized")

    item_order = ItemOrder(qtd=item_schema.qtd, color=item_schema.color,
                           size=item_schema.size, price=item_schema.price,
                           order=order_id)

    session.add(item_order)
    order.total()
    session.commit()
    return {"message": f"Item added to order {order_id} successfully",
            "item": item_order.id,
            "price": item_order.price,
            "total": order.price}


@order_router.post("/order/removeitem/{item_id}")
async def remove_item(item_id: int,
                      user: User = Depends(check_token),
                      session: Session = Depends(get_session)):

    item_order = session.query(ItemOrder).filter(
        ItemOrder.id == item_id).first()

    if not item_order:
        raise HTTPException(status_code=404, detail="Not found")

    order = session.query(Order).filter(Order.id == item_order.order).first()

    if not order:
        raise HTTPException(status_code=404, detail="Not found")

    if order.user != user.id and not user.admin:  # type: ignore
        raise HTTPException(status_code=403,
                            detail="Not authorized")

    session.delete(item_order)
    order.total()
    session.commit()
    return {"message": f"Item {item_id} removed from order {order.id}",
            "total": order.price,
            "items": order.items}
