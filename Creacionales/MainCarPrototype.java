
interface Prototype {
    Prototype clone();
}

// Clase concreta: Auto
class Car implements Prototype {
    private String model;
    private String color;
    private int topSpeed;
    private boolean turbo;

    public Car(String model, String color, int topSpeed, boolean turbo) {
        this.model = model;
        this.color = color;
        this.topSpeed = topSpeed;
        this.turbo = turbo;
    }

    // Setters
    public void setModel(String model) { this.model = model; }
    public void setColor(String color) { this.color = color; }
    public void setTopSpeed(int topSpeed) { this.topSpeed = topSpeed; }
    public void setTurbo(boolean turbo) { this.turbo = turbo; }

    @Override
    public Prototype clone() {
        return new Car(model, color, topSpeed, turbo);
    }

    @Override
    public String toString() {
        return "Auto [Modelo=" + model + ", Color=" + color + ", VelocidadMax=" + topSpeed + "km/h, Turbo=" + turbo + "]";
    }
}

// Clase principal
public class MainCarPrototype {
    public static void main(String[] args) {
        Car baseCar = new Car("Ferrari F8", "Rojo", 340, true);
        
        // Clonar coches
        Car car1 = (Car) baseCar.clone();
        car1.setColor("Negro");
        car1.setTopSpeed(350);

        Car car2 = (Car) baseCar.clone();
        car2.setModel("Lamborghini Aventador");
        car2.setTurbo(false);

        System.out.println("Base: " + baseCar);
        System.out.println("Coche1: " + car1);
        System.out.println("Coche2: " + car2);
    }
}
