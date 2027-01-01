class Solution {
public:
    vector<int> nodesBetweenCriticalPoints(ListNode* head) {
        vector<int> pos;
        int idx=0;
        ListNode* prev=nullptr;
        ListNode* cur=head;
        while(cur && cur->next){
            if(prev){
                int a=prev->val,b=cur->val,c=cur->next->val;
                if((b>a&&b>c)||(b<a&&b<c)) pos.push_back(idx);
            }
            prev=cur; cur=cur->next; idx++;
        }
        if(pos.size()<2) return {-1,-1};
        int mn=INT_MAX;
        for(size_t i=1;i<pos.size();i++) mn=min(mn,pos[i]-pos[i-1]);
        return {mn, pos.back()-pos.front()};
    }
};