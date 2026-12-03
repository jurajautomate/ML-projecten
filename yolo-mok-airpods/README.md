# yolo-mok-airpods

Voorgetraind YOLO-model (`yolo26n.pt`) bijgetraind op 68 eigen foto's (klassen `airpods` en `mok`) in 3 rondes.

## Bestanden
- `mok-en-airpods-yolo.ipynb`: training en evaluatie per ronde (met opgeslagen uitvoer)
- `live_demo.py`: live camerademo met het model uit ronde 3 (`runs/detect/train-4/weights/best.pt`)
- `dataset_voorbeeld/`: 8 voorbeeldfoto's met YOLO-labels
- `configs/`: dataset-configuraties voor ronde 2 en 3
- `runs/detect/`: trainingsgrafieken, verwarringsmatrices en modelgewichten van ronde 3

## Zelf draaien
```bash
pip install -r requirements.txt
python live_demo.py
```
Pas in `live_demo.py` eventueel `CAMERA` en `DEVICE` (`"cpu"` op niet-Mac) aan; stoppen met `q`.
