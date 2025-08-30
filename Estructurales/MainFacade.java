
class CleaningRobot {
    public void startCleaning() { System.out.println("Robot de limpieza: comenzando limpieza"); }
    public void stopCleaning() { System.out.println("Robot de limpieza: limpieza finalizada"); }
}


class CookingRobot {
    public void startCooking() { System.out.println("Robot de cocina: preparando comida"); }
    public void stopCooking() { System.out.println("Robot de cocina: comida lista"); }
}


class SecurityRobot {
    public void activateSecurity() { System.out.println("Robot de seguridad: sistema activado"); }
    public void deactivateSecurity() { System.out.println("Robot de seguridad: sistema desactivado"); }
}


class SmartHomeFacade {
    private CleaningRobot cleaningRobot;
    private CookingRobot cookingRobot;
    private SecurityRobot securityRobot;

    public SmartHomeFacade(CleaningRobot cleaningRobot, CookingRobot cookingRobot, SecurityRobot securityRobot) {
        this.cleaningRobot = cleaningRobot;
        this.cookingRobot = cookingRobot;
        this.securityRobot = securityRobot;
    }

    public void startDay() {
        System.out.println("Iniciando el día en casa...");
        cleaningRobot.startCleaning();
        cookingRobot.startCooking();
        securityRobot.deactivateSecurity();
        System.out.println("Casa lista para el día.\n");
    }

    public void endDay() {
        System.out.println("Terminando el día en casa...");
        cleaningRobot.stopCleaning();
        cookingRobot.stopCooking();
        securityRobot.activateSecurity();
        System.out.println("Casa segura y robots en reposo.\n");
    }
}


public class MainFacade {
    public static void main(String[] args) {
        CleaningRobot cleaningRobot = new CleaningRobot();
        CookingRobot cookingRobot = new CookingRobot();
        SecurityRobot securityRobot = new SecurityRobot();

        SmartHomeFacade smartHome = new SmartHomeFacade(cleaningRobot, cookingRobot, securityRobot);

        smartHome.startDay(); 
        smartHome.endDay();   
    }
}
