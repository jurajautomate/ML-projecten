# AI-minor portfolio

Twee machine learning-projecten uit mijn AI-minor aan Avans Hogeschool (2026):

| Project | Onderwerp | Belangrijkste technieken |
|---|---|---|
| [vraagvoorspelling-verse-producten](vraagvoorspelling-verse-producten/) | Dagverkoop van bakkerijproducten voorspellen als basis voor voorraadbeslissingen | Lineaire regressie, neuraal netwerk (Keras), Random Forest, XGBoost |
| [yolo-mok-airpods](yolo-mok-airpods/) | Eigen objecten herkennen en live volgen op de camera | Transfer learning (YOLO26 nano), zelf gelabelde dataset, verbeteren in 3 rondes |

## Overzicht

1. [Vraagvoorspelling voor verse producten](vraagvoorspelling-verse-producten/README.md): in drie notebooks op supermarktdata (Corporación Favorita) van lineaire regressie (R² 0,645) naar een neuraal netwerk (R² 0,883) en een tijdgebaseerde vergelijking op 2017 met Random Forest en XGBoost. XGBoost haalt een MAE van 63,2 broden per winkel per dag (R² 0,938), bijna 30% beter dan de vuistregel "vorige week" (89,9).
2. [Mok en AirPods herkennen met YOLO](yolo-mok-airpods/README.md): een voorgetraind YOLO-model bijgetraind op 68 eigen foto's in drie rondes (alleen trainingsdata aangepast op basis van foutanalyse), inclusief live camerademo (`live_demo.py`).

Jur Kiestra, student Commerciële Economie met AI-minor aan Avans Hogeschool.
