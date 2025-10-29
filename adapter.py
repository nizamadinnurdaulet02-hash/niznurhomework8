from abc import ABC, abstractmethod

# ====== Интерфейс существующей системы ======
class IPaymentProcessor(ABC):
    @abstractmethod
    def process_payment(self, amount: float):
        pass


# ====== Реализация PayPal ======
class PayPalPaymentProcessor(IPaymentProcessor):
    def process_payment(self, amount: float):
        print(f"Оплата {amount:.2f}₽ через PayPal успешно выполнена.")


# ====== Сторонняя система Stripe ======
class StripePaymentService:
    def make_transaction(self, total_amount: float):
        print(f"Транзакция на сумму {total_amount:.2f}₽ выполнена через Stripe.")


# ====== Адаптер для Stripe ======
class StripePaymentAdapter(IPaymentProcessor):
    def __init__(self, stripe_service: StripePaymentService):
        self._stripe_service = stripe_service

    def process_payment(self, amount: float):
        self._stripe_service.make_transaction(amount)


# ====== Ещё один сторонний сервис (пример) ======
class QiwiPaymentService:
    def send_money(self, rubles: float):
        print(f"Оплата {rubles:.2f}₽ проведена через QIWI.")


# ====== Адаптер для Qiwi ======
class QiwiPaymentAdapter(IPaymentProcessor):
    def __init__(self, qiwi_service: QiwiPaymentService):
        self._qiwi_service = qiwi_service

    def process_payment(self, amount: float):
        self._qiwi_service.send_money(amount)


# ====== Клиентский код ======
if __name__ == "__main__":
    paypal = PayPalPaymentProcessor()
    stripe = StripePaymentAdapter(StripePaymentService())
    qiwi = QiwiPaymentAdapter(QiwiPaymentService())

    for processor in [paypal, stripe, qiwi]:
        processor.process_payment(500.0)
