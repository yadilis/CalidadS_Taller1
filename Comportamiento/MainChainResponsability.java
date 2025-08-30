
interface PaymentStrategy {
    void pay(double amount);
}

class CreditCardPayment implements PaymentStrategy {
    private String cardNumber;

    public CreditCardPayment(String cardNumber) {
        this.cardNumber = cardNumber;
    }

    @Override
    public void pay(double amount) {
        System.out.println("Pagando $" + amount + " con tarjeta: " + cardNumber);
    }
}

class PayPalPayment implements PaymentStrategy {
    private String email;

    public PayPalPayment(String email) {
        this.email = email;
    }

    @Override
    public void pay(double amount) {
        System.out.println("Pagando $" + amount + " con PayPal: " + email);
    }
}

class ShoppingCart {
    private PaymentStrategy paymentStrategy;

    public void setPaymentStrategy(PaymentStrategy strategy) {
        this.paymentStrategy = strategy;
    }

    public void checkout(double amount) {
        if (paymentStrategy == null) {
            System.out.println("No se ha seleccionado método de pago.");
        } else {
            paymentStrategy.pay(amount);
        }
    }
}

public class MainChainResponsability {
    public static void main(String[] args) {
        ShoppingCart cart = new ShoppingCart();

        // Pago con tarjeta
        cart.setPaymentStrategy(new CreditCardPayment("1234-5678-9012-3456"));
        cart.checkout(250.0);

        // Pago con PayPal
        cart.setPaymentStrategy(new PayPalPayment("usuario@correo.com"));
        cart.checkout(100.0);
    }
}
