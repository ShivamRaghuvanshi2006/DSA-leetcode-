class Solution {
public:
    int minMoves(vector<string>& classroom, int energy) {
        int m=classroom.size(), n=classroom[0].size();
        int sx=-1,sy=-1,k=0;
        vector<vector<int>> id(m, vector<int>(n,-1));
        for(int i=0;i<m;i++) for(int j=0;j<n;j++){
            if(classroom[i][j]=='S'){ sx=i; sy=j; }
            if(classroom[i][j]=='L'){ id[i][j]=k++; }
        }
        int FULL=(k==0?0:((1<<k)-1));
        if(k==0) return 0;
        vector<vector<vector<short>>> best(m, vector<vector<short>>(n, vector<short>(1<<k,-1)));
        struct State{int x,y,mask,e,steps;};
        queue<State> q;
        q.push({sx,sy,0,energy,0});
        best[sx][sy][0]=(short)energy;
        const int dx[4]={-1,1,0,0}, dy[4]={0,0,-1,1};
        while(!q.empty()){
            auto cur=q.front(); q.pop();
            for(int dir=0;dir<4;dir++){
                int nx=cur.x+dx[dir], ny=cur.y+dy[dir];
                if(nx<0||nx>=m||ny<0||ny>=n) continue;
                if(classroom[nx][ny]=='X') continue;
                int ne=cur.e-1;
                if(ne<0) continue;
                int nmask=cur.mask;
                if(id[nx][ny]>=0) nmask|=(1<<id[nx][ny]);
                if(nmask==FULL) return cur.steps+1;
                if(classroom[nx][ny]=='R') ne=energy;
                else if(ne==0) continue;
                if(ne<=best[nx][ny][nmask]) continue;
                best[nx][ny][nmask]=(short)ne;
                q.push({nx,ny,nmask,ne,cur.steps+1});
            }
        }
        return -1;
    }
};