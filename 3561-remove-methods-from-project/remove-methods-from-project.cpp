class Solution {
public:
    vector<int> remainingMethods(int n, int k, vector<vector<int>>& invocations) {
        vector<vector<int>> adj(n);
        for(auto &e: invocations) adj[e[0]].push_back(e[1]);
        vector<char> susp(n,0);
        queue<int> q; q.push(k); susp[k]=1;
        while(!q.empty()){int u=q.front();q.pop(); for(int v:adj[u]) if(!susp[v]){susp[v]=1;q.push(v);} }
        for(auto &e: invocations){ if(!susp[e[0]] && susp[e[1]]) { vector<int> all(n); iota(all.begin(), all.end(), 0); return all; } }
        vector<int> ans; for(int i=0;i<n;i++) if(!susp[i]) ans.push_back(i); return ans;
    }
};