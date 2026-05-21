#include<bits/stdc++.h>
using namespace std;


//Function to perform binary search on a sorted array (To perform Binary Search, the array must be sorted)
//Time Complexity: O(log n)
//Space Complexity: O(1) for iterative version, O(log n) for recursive version due to call stack
//Parameters:
//arr[]: The array in which to search for the element
//l: The starting index of the array
//r: The ending index of the array
//x: The element to search for
//We dont use &(by reference) for the array parameter because arrays are passed by reference 
//by default in C++. The function will modify the original array if needed, 
//but in this case, we are only reading from the array, so it is not necessary to use &.
bool binarySearch(int arr[], int l, int r, int x){
    if(r >= l){
        int mid = l + (r - l) / 2; //To avoid overflow, we calculate the mid index using this formula instead of (l + r) / 2
        if(arr[mid] == x) return true;
        if(arr[mid] > x) return binarySearch(arr, l, mid - 1, x);
        return binarySearch(arr, mid + 1, r, x);
    }
    return false;
}

int main(){
    cout << "Binary Search Implementation\n";
    int arr[] = {2, 4, 6, 8, 10};
    int n = sizeof(arr) / sizeof(arr[0]);
    int x = 6;

    if(binarySearch(arr, 0, n - 1, x)){
        cout << "Element is present in array";
    } else {
        cout << "Element is not present in array";
    }
    
}