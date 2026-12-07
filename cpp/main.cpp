#include <stdexcept>
#include <iostream>
#include <vector>
#include <string>
#include <iomanip>
#include <cmath>


using namespace std;

struct Resultado {
    vector<double> energiaPorEquipo;
    vector<double> potenciaPorIntervalo;
    double energiaTotal = 0.0;
    double costoTotal = 0.0;
};

Resultado calcularConsumo(
    const vector<vector<double>>& matriz,
    double deltaT,
    double tarifa
) {
    if (matriz.empty() || matriz[0].empty()) {
        throw invalid_argument("La matriz esta vacia");
    }

    if (deltaT <= 0 || !isfinite(deltaT)) {
        throw invalid_argument("El tiempo debe ser positivo y finito");
    }

    if (tarifa < 0 || !isfinite(tarifa)) {
        throw invalid_argument("La tarifa debe ser positiva o cero y finita");
    }

    int filas = matriz.size();
    int columnas = matriz[0].size();

    Resultado resultado;

    resultado.energiaPorEquipo.assign(columnas, 0.0);
    resultado.potenciaPorIntervalo.assign(filas, 0.0);

    for (int i = 0; i < filas; i++) {

        if (matriz[i].size() != columnas) {
            throw invalid_argument("La matriz no es rectangular");
        }

        for (int j = 0; j < columnas; j++) {

            double potencia = matriz[i][j];

            if (potencia < 0 || !isfinite(potencia)) {
                throw invalid_argument("Potencia invalida");
            }

            resultado.energiaPorEquipo[j] +=
                potencia * deltaT / 1000.0;

            resultado.potenciaPorIntervalo[i] += potencia;
        }
    }

    for (double energia : resultado.energiaPorEquipo) {
        resultado.energiaTotal += energia;
    }

    resultado.costoTotal = resultado.energiaTotal * tarifa;

    return resultado;
}

int main() {

    int filas, columnas;
    double deltaT, tarifa;

    if (!(cin >> filas >> columnas)) {
        cerr << "Error al leer las dimensiones" << endl;
        return 1;
    }

    if (filas <= 0 || columnas <= 0) {
        cerr << "Error: dimensiones invalidas" << endl;
        return 1;
    }

    if (!(cin >> deltaT >> tarifa)) {
        cerr << "Error al leer el tiempo y la tarifa" << endl;
        return 1;
    }

    vector<vector<double>> matriz(
        filas, vector<double>(columnas)
    );

    for (int i = 0; i < filas; i++) {
        for (int j = 0; j < columnas; j++) {

            if (!(cin >> matriz[i][j])) {
                cerr << "Error: dato no numerico" << endl;
                return 1;
            }
        }
    }

    try {

        Resultado resultado = calcularConsumo(
            matriz, deltaT, tarifa
        );

        cout << fixed << setprecision(4);

        for (double energia : resultado.energiaPorEquipo) {
            cout << energia << " ";
        }

        cout << endl;
        cout << resultado.energiaTotal << endl;
        cout << resultado.costoTotal << endl;

        for (double potencia : resultado.potenciaPorIntervalo) {
            cout << potencia << " ";
        }

        cout << endl;

    } catch (const exception& e) {

        cerr << "Error: " << e.what() << endl;
        return 1;
    }

    return 0;
}