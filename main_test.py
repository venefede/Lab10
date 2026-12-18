from model.model import Model
from UI.view import View
from UI.controller import Controller
from database.dao import DAO

filiali = DAO.get_all_filiali()
print(len(filiali))
print(filiali[22])

model = Model()
model.costruisci_grafo(300)
print(model.get_num_nodes())
print(model.get_num_edges())
