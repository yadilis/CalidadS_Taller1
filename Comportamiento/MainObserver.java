import java.util.ArrayList;
import java.util.List;

interface Observer {
    void update(String weather);
}


class WeatherApp implements Observer {
    private String name;

    public WeatherApp(String name) {
        this.name = name;
    }

    @Override
    public void update(String weather) {
        System.out.println(name + " recibe actualización: " + weather);
    }
}

class WeatherStation {
    private List<Observer> observers = new ArrayList<>();
    private String weather;

    public void addObserver(Observer observer) {
        observers.add(observer);
    }

    public void removeObserver(Observer observer) {
        observers.remove(observer);
    }

    public void setWeather(String weather) {
        this.weather = weather;
        notifyObservers();
    }

    private void notifyObservers() {
        for (Observer o : observers) {
            o.update(weather);
        }
    }
}

public class MainObserver {
    public static void main(String[] args) {
        WeatherStation station = new WeatherStation();

        WeatherApp app1 = new WeatherApp("App1");
        WeatherApp app2 = new WeatherApp("App2");

        station.addObserver(app1);
        station.addObserver(app2);

        station.setWeather("Soleado");
        station.setWeather("Lluvioso");
    }
}
