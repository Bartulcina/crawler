import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from collections import deque
import networkx as nx
import matplotlib.pyplot as plt

class GraphVisualization:
 
    def __init__(self):
        
        # visual is a list which stores all 
        # the set of edges that constitutes a
        # graph
        self.visual = []
        
    # addEdge function inputs the vertices of an
    # edge and appends it to the visual list
    def addEdge(self, a, b):
        temp = [a, b]
        self.visual.append(temp)
        
    # In visualize function G is an object of
    # class Graph given by networkx G.add_edges_from(visual)
    # creates a graph with a given list
    # nx.draw_networkx(G) - plots the graph
    # plt.show() - displays the graph
    def visualize(self):
        G = nx.Graph()
        G.add_edges_from(self.visual)
        nx.draw_networkx(G)
        plt.show()

G = GraphVisualization()

start_url = "https://deltarune.com"
edges=[]
max_pages = 50

visited = set()
queue = deque([(start_url, None)])

base_domain = urlparse(start_url).netloc


def is_valid(url):
    try:
        parsed = urlparse(url)

        return parsed.netloc == base_domain
    except:
        return False


while queue and len(visited) < max_pages:
    
    url, parent = queue.popleft()

    if url in visited:
        continue

    visited.add(url)
    print("Visiting:", url)
    G.addEdge(parent, urlparse(url).path.rsplit('/',1)[-1]) if parent else None

    try:
        response = requests.get(url, timeout=5)
        soup = BeautifulSoup(response.text, "html.parser")

        for link in soup.find_all("a"):
            href = link.get("href")

            if not href:

                continue
            full_url = urljoin(url, href)
            
            if is_valid(full_url) and full_url not in visited:
                queue.append((full_url, url))

    except Exception as e:
        print("Error:", e)
G.visualize()