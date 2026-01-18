import pandas as pd
from dash import Dash, dcc, html, Input, Output, State
import dash_cytoscape as cyto
import dash
import ast


class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key):
        if self.root is None:
            self.root = BSTNode(key)
        else:
            self._insert(self.root, key)

    def _insert(self, node, key):
        if key < node.key:
            if node.left is None:
                node.left = BSTNode(key)
            else:
                self._insert(node.left, key)
        elif key > node.key:
            if node.right is None:
                node.right = BSTNode(key)
            else:
                self._insert(node.right, key)

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return node

        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left

            min_larger_node = self._find_min(node.right)
            node.key = min_larger_node.key
            node.right = self._delete(node.right, min_larger_node.key)

        return node

    def _find_min(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    def to_cytoscape_elements(self):
        elements = []
        self._to_cytoscape_elements(self.root, elements, None)
        return elements

    def _to_cytoscape_elements(self, node, elements, parent):
        if node is not None:
            elements.append({'data': {'id': node.key, 'label': str(node.key)}})
            if parent is not None:
                elements.append({'data': {'source': parent, 'target': node.key}})
            self._to_cytoscape_elements(node.left, elements, node.key)
            self._to_cytoscape_elements(node.right, elements, node.key)


def create_graph_from_dataset(data):
    nodes = []
    edges = []
    adjacency_list = {}
    edge_set = set()  
    for _, row in data.iterrows():
        try:
            coauthors_data = row['coauthors']
            if isinstance(coauthors_data, str):
                try:
                    coauthors = ast.literal_eval(coauthors_data)
                except (ValueError, SyntaxError):
                    coauthors = [coauthors_data]
            elif isinstance(coauthors_data, list):
                coauthors = coauthors_data
            else:
                print(f"Skipping row due to unknown coauthors format: {coauthors_data}")
                continue

            for author in coauthors:
                if author not in [node['data']['id'] for node in nodes]:
                    nodes.append({
                        'data': {'id': author, 'label': author},
                        'classes': 'default-node'
                    })
                if author not in adjacency_list:
                    adjacency_list[author] = []

            for i in range(len(coauthors)):
                for j in range(i + 1, len(coauthors)):
                    edge = tuple(sorted([coauthors[i], coauthors[j]]))  
                    if edge not in edge_set: 
                        edges.append({'data': {'source': coauthors[i], 'target': coauthors[j]}})
                        edge_set.add(edge) 
                        adjacency_list[coauthors[i]].append((coauthors[j], 1))  
                        adjacency_list[coauthors[j]].append((coauthors[i], 1))

        except Exception as e:
            print(f"Error processing row {row}: {e}")

    print(f"Graph created with {len(nodes)} nodes and {len(edges)} edges.")
    return nodes, edges, adjacency_list


def create_priority_queue(adjacency_list, start):
    queue = []
    visited = set()
    for neighbor, weight in adjacency_list.get(start, []):
        if neighbor not in visited:
            queue.append((neighbor, weight))
            visited.add(neighbor)
    queue.sort(key=lambda x: x[1])  
    return queue

def custom_dijkstra(adjacency_list, start, end):
    distances = {node: float('inf') for node in adjacency_list}
    distances[start] = 0
    previous_nodes = {node: None for node in adjacency_list}
    unvisited = list(adjacency_list.keys())

    while unvisited:
        current_node = min(unvisited, key=lambda node: distances[node])
        unvisited.remove(current_node)

        if distances[current_node] == float('inf'):
            break

        for neighbor, weight in adjacency_list.get(current_node, []):
            tentative_distance = distances[current_node] + weight
            if tentative_distance < distances[neighbor]:
                distances[neighbor] = tentative_distance
                previous_nodes[neighbor] = current_node

    path = []
    current_node = end
    while current_node is not None:
        path.insert(0, current_node)
        current_node = previous_nodes[current_node]

    return distances[end], path if distances[end] != float('inf') else []

def highlight_path(edges, path):
    path_edges = set(zip(path, path[1:]))
    highlighted_edges = []
    for edge in edges:
        source = edge['data']['source']
        target = edge['data']['target']
        if (source, target) in path_edges or (target, source) in path_edges:
            edge['classes'] = 'highlighted'
        highlighted_edges.append(edge)
    return highlighted_edges


app = Dash(__name__)

file_path = "C://Users//Lenovo//Downloads//PROLAB 3 - GUNCEL DATASET.xlsx"
sheet_name = 'in'
dataset = pd.read_excel(file_path, sheet_name=sheet_name)
print(dataset.head())  

nodes, edges, adjacency_list = create_graph_from_dataset(dataset)

app.layout = html.Div([
    html.Div([
        html.H2("ÇIKTI EKRANI", style={'text-align': 'center', 'background-color': '#e6f7ff', 'padding': '10px'}),
        html.Div(id='output-terminal', style={'height': '90vh', 'overflowY': 'scroll', 'background-color': 'black', 'color': 'white', 'padding': '10px', 'font-family': 'monospace'})
    ], style={'width': '20%', 'display': 'inline-block', 'vertical-align': 'top', 'background-color': '#f9f9f9', 'height': '100vh'}),

    html.Div([
        html.H2("Yazarlar Arası İşbirliği Grafı", style={'text-align': 'center', 'background-color': '#e6f7ff', 'padding': '10px'}),
        
        cyto.Cytoscape(
            id='cytoscape-graph',
            elements=nodes + edges,
            style={'width': '100%', 'height': '600px'},
            layout={
                'name': 'cose',  
                'animate': False
            },
            stylesheet=[
                {
                    'selector': 'node',
                    'style': {
                        'content': 'data(label)',
                        'background-color': '#87CEEB',  
                        'color': 'black',
                        'text-outline-width': 0.5,
                        'text-outline-color': 'white',
                        'font-size': 10,  
                        'width': 15,  
                        'height': 15
                    }
                },
                {
                    'selector': 'edge',
                    'style': {
                        'line-color': '#888',
                        'width': 1.5
                    }
                },
                {
                    'selector': '.highlighted',
                    'style': {
                        'line-color': 'red',
                        'width': 3
                    }
                }
            ]
        ),

        html.Div(id='node-data', style={'margin-top': '20px', 'text-align': 'center', 'font-size': '18px'})
    ], style={'width': '60%', 'display': 'inline-block', 'vertical-align': 'top', 'background-color': '#ffffff'}),

    html.Div([
        html.H2("SAĞ KENAR", style={'text-align': 'center', 'background-color': '#e6f7ff', 'padding': '10px'}),
        html.Label("1. Yazar ID:", style={'font-weight': 'bold'}),
        dcc.Input(id='start-id', type='text', placeholder='1. Yazar ID', style={'margin-bottom': '10px', 'width': '100%'}),
        html.Label("2. Yazar ID:", style={'font-weight': 'bold'}),
        dcc.Input(id='end-id', type='text', placeholder='2. Yazar ID', style={'margin-bottom': '20px', 'width': '100%'}),
        html.Label("Silinecek Yazar ID:", style={'font-weight': 'bold'}),
        dcc.Input(id='delete-id', type='text', placeholder='Silinecek Yazar ID', style={'margin-bottom': '20px', 'width': '100%'}),
        html.Div([
        html.Label("7. En Uzun Yol İçin Yazar ID:", style={'font-weight': 'bold'}),
        dcc.Input(id='longest-path-id', type='text', placeholder='Yazar ID', style={'margin-bottom': '10px', 'width': '100%'})
        ]),

        html.Div([
            html.Button(f"{i}. İster", id=f"ister-btn-{i}", style={
                'margin-bottom': '10px',
                'width': '100%',
                'background-color': '#d9f7be'
            }) for i in range(1, 8)
        ])
    ], style={'width': '20%', 'display': 'inline-block', 'vertical-align': 'top', 'background-color': '#f9f9f9', 'height': '100vh'})
])
@app.callback(
    [Output('cytoscape-graph', 'elements'), Output('output-terminal', 'children')],
    [
        Input('ister-btn-1', 'n_clicks'),
        Input('ister-btn-2', 'n_clicks'),
        Input('ister-btn-3', 'n_clicks'),
        Input('ister-btn-4', 'n_clicks'),
        Input('ister-btn-5', 'n_clicks'),
        Input('ister-btn-6', 'n_clicks'),
        Input('ister-btn-7', 'n_clicks')
    ],
    [
        State('start-id', 'value'),
        State('end-id', 'value'),
        State('delete-id', 'value'),
        State('longest-path-id', 'value')
    ]
)
def handle_callbacks(btn1_clicks, btn2_clicks, btn3_clicks, btn4_clicks, btn5_clicks, btn6_clicks, btn7_clicks, start_id, end_id, delete_id, longest_path_id):
    ctx = dash.callback_context

    if not ctx.triggered:
        return nodes + edges, "Lütfen bir butona tıklayın."

    triggered_id = ctx.triggered[0]['prop_id'].split('.')[0]

  
    if triggered_id == 'ister-btn-1':
        if not start_id or not end_id:
            return nodes + edges, "Lütfen iki yazar ID'si girin."
        
        cost, path = custom_dijkstra(adjacency_list, start_id, end_id)
        if path:
            highlighted_edges = highlight_path(edges, path)
            path_str = " -> ".join(path)
            return nodes + highlighted_edges, f"En kısa yol: {path_str}\nToplam maliyet: {cost}"
        
        return nodes + edges, "Belirtilen yazarlar arasında bağlantılı bir yol bulunamadı."

   
    elif triggered_id == 'ister-btn-2':
        if not start_id:
            return nodes + edges, "Lütfen bir yazar ID'si girin."

        queue = create_priority_queue(adjacency_list, start_id)
        queue_str = "\n".join([f"{item[0]}: {item[1]} ağırlık" for item in queue])
        return nodes + edges, f"Kuyruk:\n{queue_str}"

    
    elif triggered_id == 'ister-btn-3':
        if not delete_id:
            return nodes + edges, "Lütfen silinecek bir yazar ID'si girin."

        bst = BinarySearchTree()
        for edge in edges:
            source = edge['data']['source']
            target = edge['data']['target']
            bst.insert(source)
            bst.insert(target)

        bst.delete(delete_id)
        updated_elements = bst.to_cytoscape_elements()
        return updated_elements, f"Yazar {delete_id} ağacı silindi."

    
    elif triggered_id == 'ister-btn-4':
        if not start_id:
            return nodes + edges, "Lütfen bir yazar ID'si girin."

        distances = {}
        for neighbor in adjacency_list.get(start_id, []):
            dist, _ = custom_dijkstra(adjacency_list, start_id, neighbor[0])
            distances[neighbor[0]] = dist

        table = "\n".join([f"{key}: {value}" for key, value in distances.items()])
        return nodes + edges, f"Kısa yollar:\n{table}"

   
    elif triggered_id == 'ister-btn-5':
        if not start_id:
            return nodes + edges, "Lütfen bir yazar ID'si girin."

        collaborators = adjacency_list.get(start_id, [])
        count = len(collaborators)
        return nodes + edges, f"{start_id} yazarının işbirliği yaptığı yazar sayısı: {count}"

   
    elif triggered_id == 'ister-btn-6':
        max_collaborations = 0
        max_author = None
        for author, collaborators in adjacency_list.items():
            if len(collaborators) > max_collaborations:
                max_collaborations = len(collaborators)
                max_author = author
        return nodes + edges, f"En çok işbirliği yapan yazar: {max_author} ({max_collaborations} işbirliği)"

   
    elif triggered_id == 'ister-btn-7':
        if not longest_path_id:
            return nodes + edges, "Lütfen bir yazar ID'si girin."

        def dfs_longest_path(node, visited):
            visited.add(node)
            max_length = 0
            max_path = []
            for neighbor, _ in adjacency_list.get(node, []):
                if neighbor not in visited:
                    length, path = dfs_longest_path(neighbor, visited)
                    if length > max_length:
                        max_length = length
                        max_path = path
            visited.remove(node)
            return max_length + 1, [node] + max_path

        if longest_path_id not in adjacency_list:
            return nodes + edges, "Geçerli bir yazar ID'si girin."

        _, longest_path = dfs_longest_path(longest_path_id, set())
        if longest_path:
            highlighted_edges = highlight_path(edges, longest_path)
            path_str = " -> ".join(longest_path)
            return nodes + highlighted_edges, f"En uzun yol: {path_str} (Uzunluk: {len(longest_path)})"

        return nodes + edges, "Belirtilen yazardan bir yol bulunamadı."

@app.callback(
    Output('node-data', 'children'),
    Input('cytoscape-graph', 'tapNodeData')
)
def display_node_data(data):
    if data:
        author_id = data['id']
        author_name = data['label']
        related_articles = dataset[dataset['coauthors'].str.contains(author_id, na=False)]['paper_title']
        article_list = "\n".join(related_articles)
        return f"Seçilen Yazar: {author_name}", f"Makale Listesi:\n{article_list}"
    return "Bir node seçiniz.", ""
if __name__ == "__main__":
    app.run_server(debug=True)
