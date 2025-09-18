from scipy.cluster.hierarchy import dendrogram, linkage

class HierarchicalCluster:
    def __init__(self, data):
        self.data = data
    def perform_clustering(self, **kwargs):
        self.hier_cluster = linkage(self.data, method='ward', kwargs=kwargs)
        dendrogram(self.hier_cluster)
        return self.hier_cluster