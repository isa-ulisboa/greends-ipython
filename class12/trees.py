# trees.py: starting script for Class 12, Parts 3 to 5
# Tree inventory of a park: one tuple per tree,
# (tree_id, species, dbh_cm, height_m)
# dbh: diameter at breast height (1.30 m), in centimetres

TREES = [
    ("T01", "Quercus suber", 41.0, 11.5),
    ("T02", "Quercus suber", 18.5, 6.0),
    ("T03", "Pinus pinea", 52.0, 16.0),
    ("T04", "Olea europaea", 29.0, 5.5),
    ("T05", "Quercus suber", 33.5, 9.0),
    ("T06", "Platanus x hispanica", 61.0, 22.0),
    ("T07", "Ceratonia siliqua", 24.0, 7.0),
    ("T08", "Pinus pinea", 38.0, 13.5),
    ("T09", "Jacaranda mimosifolia", 21.0, 8.0),
    ("T10", "Olea europaea", 35.5, 6.5),
    ("T11", "Quercus suber", 25.5, 8.0),
    ("T12", "Quercus faginea", 27.0, 10.0),
]


def main():
    print(*TREES, sep="\n")


if __name__ == "__main__":
    main()
