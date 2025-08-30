
interface Clothing {
    String getDescription();
    double cost();
}


class Shirt implements Clothing {
    @Override
    public String getDescription() {
        return "Camiseta básica";
    }

    @Override
    public double cost() {
        return 20.0;
    }
}


abstract class ClothingDecorator implements Clothing {
    protected Clothing decoratedClothing;

    public ClothingDecorator(Clothing clothing) {
        this.decoratedClothing = clothing;
    }

    @Override
    public String getDescription() {
        return decoratedClothing.getDescription();
    }

    @Override
    public double cost() {
        return decoratedClothing.cost();
    }
}


class PrintDesignDecorator extends ClothingDecorator {
    public PrintDesignDecorator(Clothing clothing) {
        super(clothing);
    }

    @Override
    public String getDescription() {
        return decoratedClothing.getDescription() + ", con diseño impreso";
    }

    @Override
    public double cost() {
        return decoratedClothing.cost() + 5.0;
    }
}

class EmbroideryDecorator extends ClothingDecorator {
    public EmbroideryDecorator(Clothing clothing) {
        super(clothing);
    }

    @Override
    public String getDescription() {
        return decoratedClothing.getDescription() + ", con bordado";
    }

    @Override
    public double cost() {
        return decoratedClothing.cost() + 7.0;
    }
}

class PatchesDecorator extends ClothingDecorator {
    public PatchesDecorator(Clothing clothing) {
        super(clothing);
    }

    @Override
    public String getDescription() {
        return decoratedClothing.getDescription() + ", con parches decorativos";
    }

    @Override
    public double cost() {
        return decoratedClothing.cost() + 3.5;
    }
}


public class MainDecorator {
    public static void main(String[] args) {
        Clothing myShirt = new Shirt();
        System.out.println(myShirt.getDescription() + " $" + myShirt.cost());

       
        myShirt = new PrintDesignDecorator(myShirt);
        System.out.println(myShirt.getDescription() + " $" + myShirt.cost());

        myShirt = new EmbroideryDecorator(myShirt);
        System.out.println(myShirt.getDescription() + " $" + myShirt.cost());

    
        myShirt = new PatchesDecorator(myShirt);
        System.out.println(myShirt.getDescription() + " $" + myShirt.cost());
    }
}
