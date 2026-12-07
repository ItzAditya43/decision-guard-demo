export function cartTotal(cart) {
  return cart.items.reduce((s, i) => s + i.price * i.qty, 0);
}
