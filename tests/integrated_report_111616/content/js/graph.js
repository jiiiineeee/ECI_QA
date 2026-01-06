/*
   Licensed to the Apache Software Foundation (ASF) under one or more
   contributor license agreements.  See the NOTICE file distributed with
   this work for additional information regarding copyright ownership.
   The ASF licenses this file to You under the Apache License, Version 2.0
   (the "License"); you may not use this file except in compliance with
   the License.  You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
*/
$(document).ready(function() {

    $(".click-title").mouseenter( function(    e){
        e.preventDefault();
        this.style.cursor="pointer";
    });
    $(".click-title").mousedown( function(event){
        event.preventDefault();
    });

    // Ugly code while this script is shared among several pages
    try{
        refreshHitsPerSecond(true);
    } catch(e){}
    try{
        refreshResponseTimeOverTime(true);
    } catch(e){}
    try{
        refreshResponseTimePercentiles();
    } catch(e){}
});


var responseTimePercentilesInfos = {
        data: {"result": {"minY": 20.0, "minX": 0.0, "maxY": 11898.0, "series": [{"data": [[0.0, 20.0], [0.1, 28.0], [0.2, 32.0], [0.3, 35.0], [0.4, 36.0], [0.5, 37.0], [0.6, 38.0], [0.7, 39.0], [0.8, 39.0], [0.9, 40.0], [1.0, 40.0], [1.1, 41.0], [1.2, 41.0], [1.3, 41.0], [1.4, 42.0], [1.5, 42.0], [1.6, 42.0], [1.7, 43.0], [1.8, 43.0], [1.9, 43.0], [2.0, 43.0], [2.1, 44.0], [2.2, 44.0], [2.3, 44.0], [2.4, 44.0], [2.5, 44.0], [2.6, 45.0], [2.7, 45.0], [2.8, 45.0], [2.9, 45.0], [3.0, 45.0], [3.1, 46.0], [3.2, 46.0], [3.3, 46.0], [3.4, 46.0], [3.5, 46.0], [3.6, 46.0], [3.7, 47.0], [3.8, 47.0], [3.9, 47.0], [4.0, 47.0], [4.1, 47.0], [4.2, 47.0], [4.3, 47.0], [4.4, 47.0], [4.5, 48.0], [4.6, 48.0], [4.7, 48.0], [4.8, 48.0], [4.9, 48.0], [5.0, 48.0], [5.1, 48.0], [5.2, 48.0], [5.3, 49.0], [5.4, 49.0], [5.5, 49.0], [5.6, 49.0], [5.7, 49.0], [5.8, 49.0], [5.9, 49.0], [6.0, 49.0], [6.1, 49.0], [6.2, 50.0], [6.3, 50.0], [6.4, 50.0], [6.5, 50.0], [6.6, 50.0], [6.7, 50.0], [6.8, 50.0], [6.9, 50.0], [7.0, 50.0], [7.1, 51.0], [7.2, 51.0], [7.3, 51.0], [7.4, 51.0], [7.5, 51.0], [7.6, 51.0], [7.7, 51.0], [7.8, 51.0], [7.9, 51.0], [8.0, 51.0], [8.1, 51.0], [8.2, 52.0], [8.3, 52.0], [8.4, 52.0], [8.5, 52.0], [8.6, 52.0], [8.7, 52.0], [8.8, 52.0], [8.9, 52.0], [9.0, 52.0], [9.1, 52.0], [9.2, 52.0], [9.3, 53.0], [9.4, 53.0], [9.5, 53.0], [9.6, 53.0], [9.7, 53.0], [9.8, 53.0], [9.9, 53.0], [10.0, 53.0], [10.1, 53.0], [10.2, 53.0], [10.3, 53.0], [10.4, 53.0], [10.5, 53.0], [10.6, 54.0], [10.7, 54.0], [10.8, 54.0], [10.9, 54.0], [11.0, 54.0], [11.1, 54.0], [11.2, 54.0], [11.3, 54.0], [11.4, 54.0], [11.5, 54.0], [11.6, 54.0], [11.7, 54.0], [11.8, 55.0], [11.9, 55.0], [12.0, 55.0], [12.1, 55.0], [12.2, 55.0], [12.3, 55.0], [12.4, 55.0], [12.5, 55.0], [12.6, 55.0], [12.7, 55.0], [12.8, 55.0], [12.9, 55.0], [13.0, 55.0], [13.1, 56.0], [13.2, 56.0], [13.3, 56.0], [13.4, 56.0], [13.5, 56.0], [13.6, 56.0], [13.7, 56.0], [13.8, 56.0], [13.9, 56.0], [14.0, 56.0], [14.1, 56.0], [14.2, 56.0], [14.3, 56.0], [14.4, 56.0], [14.5, 57.0], [14.6, 57.0], [14.7, 57.0], [14.8, 57.0], [14.9, 57.0], [15.0, 57.0], [15.1, 57.0], [15.2, 57.0], [15.3, 57.0], [15.4, 57.0], [15.5, 57.0], [15.6, 57.0], [15.7, 57.0], [15.8, 57.0], [15.9, 57.0], [16.0, 58.0], [16.1, 58.0], [16.2, 58.0], [16.3, 58.0], [16.4, 58.0], [16.5, 58.0], [16.6, 58.0], [16.7, 58.0], [16.8, 58.0], [16.9, 58.0], [17.0, 58.0], [17.1, 58.0], [17.2, 58.0], [17.3, 58.0], [17.4, 59.0], [17.5, 59.0], [17.6, 59.0], [17.7, 59.0], [17.8, 59.0], [17.9, 59.0], [18.0, 59.0], [18.1, 59.0], [18.2, 59.0], [18.3, 59.0], [18.4, 59.0], [18.5, 59.0], [18.6, 59.0], [18.7, 59.0], [18.8, 59.0], [18.9, 60.0], [19.0, 60.0], [19.1, 60.0], [19.2, 60.0], [19.3, 60.0], [19.4, 60.0], [19.5, 60.0], [19.6, 60.0], [19.7, 60.0], [19.8, 60.0], [19.9, 60.0], [20.0, 60.0], [20.1, 60.0], [20.2, 60.0], [20.3, 60.0], [20.4, 61.0], [20.5, 61.0], [20.6, 61.0], [20.7, 61.0], [20.8, 61.0], [20.9, 61.0], [21.0, 61.0], [21.1, 61.0], [21.2, 61.0], [21.3, 61.0], [21.4, 61.0], [21.5, 61.0], [21.6, 61.0], [21.7, 61.0], [21.8, 61.0], [21.9, 61.0], [22.0, 62.0], [22.1, 62.0], [22.2, 62.0], [22.3, 62.0], [22.4, 62.0], [22.5, 62.0], [22.6, 62.0], [22.7, 62.0], [22.8, 62.0], [22.9, 62.0], [23.0, 62.0], [23.1, 62.0], [23.2, 62.0], [23.3, 62.0], [23.4, 62.0], [23.5, 63.0], [23.6, 63.0], [23.7, 63.0], [23.8, 63.0], [23.9, 63.0], [24.0, 63.0], [24.1, 63.0], [24.2, 63.0], [24.3, 63.0], [24.4, 63.0], [24.5, 63.0], [24.6, 63.0], [24.7, 63.0], [24.8, 63.0], [24.9, 63.0], [25.0, 63.0], [25.1, 64.0], [25.2, 64.0], [25.3, 64.0], [25.4, 64.0], [25.5, 64.0], [25.6, 64.0], [25.7, 64.0], [25.8, 64.0], [25.9, 64.0], [26.0, 64.0], [26.1, 64.0], [26.2, 64.0], [26.3, 64.0], [26.4, 64.0], [26.5, 64.0], [26.6, 64.0], [26.7, 65.0], [26.8, 65.0], [26.9, 65.0], [27.0, 65.0], [27.1, 65.0], [27.2, 65.0], [27.3, 65.0], [27.4, 65.0], [27.5, 65.0], [27.6, 65.0], [27.7, 65.0], [27.8, 65.0], [27.9, 65.0], [28.0, 65.0], [28.1, 65.0], [28.2, 65.0], [28.3, 66.0], [28.4, 66.0], [28.5, 66.0], [28.6, 66.0], [28.7, 66.0], [28.8, 66.0], [28.9, 66.0], [29.0, 66.0], [29.1, 66.0], [29.2, 66.0], [29.3, 66.0], [29.4, 66.0], [29.5, 66.0], [29.6, 66.0], [29.7, 66.0], [29.8, 66.0], [29.9, 67.0], [30.0, 67.0], [30.1, 67.0], [30.2, 67.0], [30.3, 67.0], [30.4, 67.0], [30.5, 67.0], [30.6, 67.0], [30.7, 67.0], [30.8, 67.0], [30.9, 67.0], [31.0, 67.0], [31.1, 67.0], [31.2, 67.0], [31.3, 67.0], [31.4, 67.0], [31.5, 68.0], [31.6, 68.0], [31.7, 68.0], [31.8, 68.0], [31.9, 68.0], [32.0, 68.0], [32.1, 68.0], [32.2, 68.0], [32.3, 68.0], [32.4, 68.0], [32.5, 68.0], [32.6, 68.0], [32.7, 68.0], [32.8, 68.0], [32.9, 68.0], [33.0, 69.0], [33.1, 69.0], [33.2, 69.0], [33.3, 69.0], [33.4, 69.0], [33.5, 69.0], [33.6, 69.0], [33.7, 69.0], [33.8, 69.0], [33.9, 69.0], [34.0, 69.0], [34.1, 69.0], [34.2, 69.0], [34.3, 69.0], [34.4, 69.0], [34.5, 70.0], [34.6, 70.0], [34.7, 70.0], [34.8, 70.0], [34.9, 70.0], [35.0, 70.0], [35.1, 70.0], [35.2, 70.0], [35.3, 70.0], [35.4, 70.0], [35.5, 70.0], [35.6, 70.0], [35.7, 70.0], [35.8, 70.0], [35.9, 70.0], [36.0, 71.0], [36.1, 71.0], [36.2, 71.0], [36.3, 71.0], [36.4, 71.0], [36.5, 71.0], [36.6, 71.0], [36.7, 71.0], [36.8, 71.0], [36.9, 71.0], [37.0, 71.0], [37.1, 71.0], [37.2, 71.0], [37.3, 71.0], [37.4, 71.0], [37.5, 72.0], [37.6, 72.0], [37.7, 72.0], [37.8, 72.0], [37.9, 72.0], [38.0, 72.0], [38.1, 72.0], [38.2, 72.0], [38.3, 72.0], [38.4, 72.0], [38.5, 72.0], [38.6, 72.0], [38.7, 72.0], [38.8, 72.0], [38.9, 73.0], [39.0, 73.0], [39.1, 73.0], [39.2, 73.0], [39.3, 73.0], [39.4, 73.0], [39.5, 73.0], [39.6, 73.0], [39.7, 73.0], [39.8, 73.0], [39.9, 73.0], [40.0, 73.0], [40.1, 73.0], [40.2, 73.0], [40.3, 73.0], [40.4, 74.0], [40.5, 74.0], [40.6, 74.0], [40.7, 74.0], [40.8, 74.0], [40.9, 74.0], [41.0, 74.0], [41.1, 74.0], [41.2, 74.0], [41.3, 74.0], [41.4, 74.0], [41.5, 74.0], [41.6, 74.0], [41.7, 74.0], [41.8, 75.0], [41.9, 75.0], [42.0, 75.0], [42.1, 75.0], [42.2, 75.0], [42.3, 75.0], [42.4, 75.0], [42.5, 75.0], [42.6, 75.0], [42.7, 75.0], [42.8, 75.0], [42.9, 75.0], [43.0, 75.0], [43.1, 76.0], [43.2, 76.0], [43.3, 76.0], [43.4, 76.0], [43.5, 76.0], [43.6, 76.0], [43.7, 76.0], [43.8, 76.0], [43.9, 76.0], [44.0, 76.0], [44.1, 76.0], [44.2, 76.0], [44.3, 76.0], [44.4, 77.0], [44.5, 77.0], [44.6, 77.0], [44.7, 77.0], [44.8, 77.0], [44.9, 77.0], [45.0, 77.0], [45.1, 77.0], [45.2, 77.0], [45.3, 77.0], [45.4, 77.0], [45.5, 77.0], [45.6, 77.0], [45.7, 78.0], [45.8, 78.0], [45.9, 78.0], [46.0, 78.0], [46.1, 78.0], [46.2, 78.0], [46.3, 78.0], [46.4, 78.0], [46.5, 78.0], [46.6, 78.0], [46.7, 78.0], [46.8, 78.0], [46.9, 79.0], [47.0, 79.0], [47.1, 79.0], [47.2, 79.0], [47.3, 79.0], [47.4, 79.0], [47.5, 79.0], [47.6, 79.0], [47.7, 79.0], [47.8, 79.0], [47.9, 79.0], [48.0, 79.0], [48.1, 79.0], [48.2, 80.0], [48.3, 80.0], [48.4, 80.0], [48.5, 80.0], [48.6, 80.0], [48.7, 80.0], [48.8, 80.0], [48.9, 80.0], [49.0, 80.0], [49.1, 80.0], [49.2, 80.0], [49.3, 80.0], [49.4, 81.0], [49.5, 81.0], [49.6, 81.0], [49.7, 81.0], [49.8, 81.0], [49.9, 81.0], [50.0, 81.0], [50.1, 81.0], [50.2, 81.0], [50.3, 81.0], [50.4, 81.0], [50.5, 82.0], [50.6, 82.0], [50.7, 82.0], [50.8, 82.0], [50.9, 82.0], [51.0, 82.0], [51.1, 82.0], [51.2, 82.0], [51.3, 82.0], [51.4, 82.0], [51.5, 82.0], [51.6, 83.0], [51.7, 83.0], [51.8, 83.0], [51.9, 83.0], [52.0, 83.0], [52.1, 83.0], [52.2, 83.0], [52.3, 83.0], [52.4, 83.0], [52.5, 83.0], [52.6, 83.0], [52.7, 83.0], [52.8, 84.0], [52.9, 84.0], [53.0, 84.0], [53.1, 84.0], [53.2, 84.0], [53.3, 84.0], [53.4, 84.0], [53.5, 84.0], [53.6, 84.0], [53.7, 84.0], [53.8, 85.0], [53.9, 85.0], [54.0, 85.0], [54.1, 85.0], [54.2, 85.0], [54.3, 85.0], [54.4, 85.0], [54.5, 85.0], [54.6, 85.0], [54.7, 85.0], [54.8, 85.0], [54.9, 86.0], [55.0, 86.0], [55.1, 86.0], [55.2, 86.0], [55.3, 86.0], [55.4, 86.0], [55.5, 86.0], [55.6, 86.0], [55.7, 86.0], [55.8, 87.0], [55.9, 87.0], [56.0, 87.0], [56.1, 87.0], [56.2, 87.0], [56.3, 87.0], [56.4, 87.0], [56.5, 87.0], [56.6, 87.0], [56.7, 87.0], [56.8, 88.0], [56.9, 88.0], [57.0, 88.0], [57.1, 88.0], [57.2, 88.0], [57.3, 88.0], [57.4, 88.0], [57.5, 88.0], [57.6, 88.0], [57.7, 88.0], [57.8, 89.0], [57.9, 89.0], [58.0, 89.0], [58.1, 89.0], [58.2, 89.0], [58.3, 89.0], [58.4, 89.0], [58.5, 89.0], [58.6, 89.0], [58.7, 90.0], [58.8, 90.0], [58.9, 90.0], [59.0, 90.0], [59.1, 90.0], [59.2, 90.0], [59.3, 90.0], [59.4, 90.0], [59.5, 90.0], [59.6, 91.0], [59.7, 91.0], [59.8, 91.0], [59.9, 91.0], [60.0, 91.0], [60.1, 91.0], [60.2, 91.0], [60.3, 91.0], [60.4, 91.0], [60.5, 92.0], [60.6, 92.0], [60.7, 92.0], [60.8, 92.0], [60.9, 92.0], [61.0, 92.0], [61.1, 92.0], [61.2, 92.0], [61.3, 93.0], [61.4, 93.0], [61.5, 93.0], [61.6, 93.0], [61.7, 93.0], [61.8, 93.0], [61.9, 93.0], [62.0, 93.0], [62.1, 94.0], [62.2, 94.0], [62.3, 94.0], [62.4, 94.0], [62.5, 94.0], [62.6, 94.0], [62.7, 94.0], [62.8, 95.0], [62.9, 95.0], [63.0, 95.0], [63.1, 95.0], [63.2, 95.0], [63.3, 95.0], [63.4, 95.0], [63.5, 95.0], [63.6, 96.0], [63.7, 96.0], [63.8, 96.0], [63.9, 96.0], [64.0, 96.0], [64.1, 96.0], [64.2, 96.0], [64.3, 97.0], [64.4, 97.0], [64.5, 97.0], [64.6, 97.0], [64.7, 97.0], [64.8, 97.0], [64.9, 97.0], [65.0, 98.0], [65.1, 98.0], [65.2, 98.0], [65.3, 98.0], [65.4, 98.0], [65.5, 98.0], [65.6, 98.0], [65.7, 99.0], [65.8, 99.0], [65.9, 99.0], [66.0, 99.0], [66.1, 99.0], [66.2, 99.0], [66.3, 100.0], [66.4, 100.0], [66.5, 100.0], [66.6, 100.0], [66.7, 100.0], [66.8, 100.0], [66.9, 100.0], [67.0, 101.0], [67.1, 101.0], [67.2, 101.0], [67.3, 101.0], [67.4, 101.0], [67.5, 101.0], [67.6, 102.0], [67.7, 102.0], [67.8, 102.0], [67.9, 102.0], [68.0, 102.0], [68.1, 102.0], [68.2, 103.0], [68.3, 103.0], [68.4, 103.0], [68.5, 103.0], [68.6, 103.0], [68.7, 103.0], [68.8, 104.0], [68.9, 104.0], [69.0, 104.0], [69.1, 104.0], [69.2, 104.0], [69.3, 104.0], [69.4, 105.0], [69.5, 105.0], [69.6, 105.0], [69.7, 105.0], [69.8, 105.0], [69.9, 106.0], [70.0, 106.0], [70.1, 106.0], [70.2, 106.0], [70.3, 106.0], [70.4, 107.0], [70.5, 107.0], [70.6, 107.0], [70.7, 107.0], [70.8, 107.0], [70.9, 108.0], [71.0, 108.0], [71.1, 108.0], [71.2, 108.0], [71.3, 108.0], [71.4, 109.0], [71.5, 109.0], [71.6, 109.0], [71.7, 109.0], [71.8, 109.0], [71.9, 110.0], [72.0, 110.0], [72.1, 110.0], [72.2, 110.0], [72.3, 111.0], [72.4, 111.0], [72.5, 111.0], [72.6, 111.0], [72.7, 111.0], [72.8, 112.0], [72.9, 112.0], [73.0, 112.0], [73.1, 112.0], [73.2, 112.0], [73.3, 113.0], [73.4, 113.0], [73.5, 113.0], [73.6, 113.0], [73.7, 114.0], [73.8, 114.0], [73.9, 114.0], [74.0, 114.0], [74.1, 115.0], [74.2, 115.0], [74.3, 115.0], [74.4, 115.0], [74.5, 116.0], [74.6, 116.0], [74.7, 116.0], [74.8, 116.0], [74.9, 117.0], [75.0, 117.0], [75.1, 117.0], [75.2, 117.0], [75.3, 118.0], [75.4, 118.0], [75.5, 118.0], [75.6, 119.0], [75.7, 119.0], [75.8, 119.0], [75.9, 119.0], [76.0, 120.0], [76.1, 120.0], [76.2, 120.0], [76.3, 121.0], [76.4, 121.0], [76.5, 121.0], [76.6, 121.0], [76.7, 122.0], [76.8, 122.0], [76.9, 122.0], [77.0, 123.0], [77.1, 123.0], [77.2, 123.0], [77.3, 124.0], [77.4, 124.0], [77.5, 124.0], [77.6, 125.0], [77.7, 125.0], [77.8, 125.0], [77.9, 126.0], [78.0, 126.0], [78.1, 126.0], [78.2, 127.0], [78.3, 127.0], [78.4, 127.0], [78.5, 128.0], [78.6, 128.0], [78.7, 128.0], [78.8, 129.0], [78.9, 129.0], [79.0, 129.0], [79.1, 130.0], [79.2, 130.0], [79.3, 130.0], [79.4, 131.0], [79.5, 131.0], [79.6, 131.0], [79.7, 132.0], [79.8, 132.0], [79.9, 133.0], [80.0, 133.0], [80.1, 133.0], [80.2, 134.0], [80.3, 134.0], [80.4, 135.0], [80.5, 135.0], [80.6, 135.0], [80.7, 136.0], [80.8, 136.0], [80.9, 137.0], [81.0, 137.0], [81.1, 137.0], [81.2, 138.0], [81.3, 138.0], [81.4, 139.0], [81.5, 139.0], [81.6, 140.0], [81.7, 140.0], [81.8, 140.0], [81.9, 141.0], [82.0, 141.0], [82.1, 142.0], [82.2, 142.0], [82.3, 143.0], [82.4, 144.0], [82.5, 144.0], [82.6, 145.0], [82.7, 145.0], [82.8, 146.0], [82.9, 146.0], [83.0, 147.0], [83.1, 147.0], [83.2, 148.0], [83.3, 148.0], [83.4, 149.0], [83.5, 150.0], [83.6, 150.0], [83.7, 151.0], [83.8, 151.0], [83.9, 152.0], [84.0, 153.0], [84.1, 153.0], [84.2, 154.0], [84.3, 154.0], [84.4, 155.0], [84.5, 156.0], [84.6, 156.0], [84.7, 157.0], [84.8, 157.0], [84.9, 158.0], [85.0, 159.0], [85.1, 160.0], [85.2, 160.0], [85.3, 161.0], [85.4, 162.0], [85.5, 162.0], [85.6, 163.0], [85.7, 164.0], [85.8, 165.0], [85.9, 165.0], [86.0, 166.0], [86.1, 167.0], [86.2, 168.0], [86.3, 169.0], [86.4, 169.0], [86.5, 170.0], [86.6, 171.0], [86.7, 172.0], [86.8, 173.0], [86.9, 174.0], [87.0, 175.0], [87.1, 175.0], [87.2, 176.0], [87.3, 177.0], [87.4, 179.0], [87.5, 180.0], [87.6, 181.0], [87.7, 182.0], [87.8, 183.0], [87.9, 184.0], [88.0, 185.0], [88.1, 186.0], [88.2, 187.0], [88.3, 189.0], [88.4, 190.0], [88.5, 191.0], [88.6, 193.0], [88.7, 194.0], [88.8, 195.0], [88.9, 197.0], [89.0, 198.0], [89.1, 199.0], [89.2, 201.0], [89.3, 203.0], [89.4, 204.0], [89.5, 206.0], [89.6, 207.0], [89.7, 209.0], [89.8, 211.0], [89.9, 213.0], [90.0, 214.0], [90.1, 216.0], [90.2, 218.0], [90.3, 220.0], [90.4, 222.0], [90.5, 224.0], [90.6, 226.0], [90.7, 228.0], [90.8, 231.0], [90.9, 233.0], [91.0, 235.0], [91.1, 237.0], [91.2, 240.0], [91.3, 242.0], [91.4, 244.0], [91.5, 247.0], [91.6, 250.0], [91.7, 253.0], [91.8, 255.0], [91.9, 258.0], [92.0, 261.0], [92.1, 264.0], [92.2, 267.0], [92.3, 270.0], [92.4, 274.0], [92.5, 277.0], [92.6, 281.0], [92.7, 284.0], [92.8, 288.0], [92.9, 292.0], [93.0, 295.0], [93.1, 299.0], [93.2, 303.0], [93.3, 308.0], [93.4, 312.0], [93.5, 316.0], [93.6, 320.0], [93.7, 325.0], [93.8, 329.0], [93.9, 334.0], [94.0, 339.0], [94.1, 343.0], [94.2, 348.0], [94.3, 353.0], [94.4, 358.0], [94.5, 363.0], [94.6, 368.0], [94.7, 374.0], [94.8, 379.0], [94.9, 384.0], [95.0, 390.0], [95.1, 396.0], [95.2, 401.0], [95.3, 407.0], [95.4, 414.0], [95.5, 420.0], [95.6, 427.0], [95.7, 434.0], [95.8, 440.0], [95.9, 446.0], [96.0, 453.0], [96.1, 460.0], [96.2, 468.0], [96.3, 476.0], [96.4, 484.0], [96.5, 493.0], [96.6, 502.0], [96.7, 513.0], [96.8, 523.0], [96.9, 535.0], [97.0, 546.0], [97.1, 560.0], [97.2, 575.0], [97.3, 590.0], [97.4, 608.0], [97.5, 626.0], [97.6, 645.0], [97.7, 664.0], [97.8, 687.0], [97.9, 709.0], [98.0, 734.0], [98.1, 765.0], [98.2, 802.0], [98.3, 846.0], [98.4, 887.0], [98.5, 929.0], [98.6, 979.0], [98.7, 1033.0], [98.8, 1088.0], [98.9, 1156.0], [99.0, 1218.0], [99.1, 1288.0], [99.2, 1373.0], [99.3, 1466.0], [99.4, 1573.0], [99.5, 1697.0], [99.6, 1870.0], [99.7, 2160.0], [99.8, 2728.0], [99.9, 4757.0]], "isOverall": false, "label": "get_network", "isController": false}], "supportsControllersDiscrimination": true, "maxX": 100.0, "title": "Response Time Percentiles"}},
        getOptions: function() {
            return {
                series: {
                    points: { show: false }
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: '#legendResponseTimePercentiles'
                },
                xaxis: {
                    tickDecimals: 1,
                    axisLabel: "Percentiles",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Percentile value in ms",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s : %x.2 percentile was %y ms"
                },
                selection: { mode: "xy" },
            };
        },
        createGraph: function() {
            var data = this.data;
            var dataset = prepareData(data.result.series, $("#choicesResponseTimePercentiles"));
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotResponseTimesPercentiles"), dataset, options);
            // setup overview
            $.plot($("#overviewResponseTimesPercentiles"), dataset, prepareOverviewOptions(options));
        }
};

/**
 * @param elementId Id of element where we display message
 */
function setEmptyGraph(elementId) {
    $(function() {
        $(elementId).text("No graph series with filter="+seriesFilter);
    });
}

// Response times percentiles
function refreshResponseTimePercentiles() {
    var infos = responseTimePercentilesInfos;
    prepareSeries(infos.data);
    if(infos.data.result.series.length == 0) {
        setEmptyGraph("#bodyResponseTimePercentiles");
        return;
    }
    if (isGraph($("#flotResponseTimesPercentiles"))){
        infos.createGraph();
    } else {
        var choiceContainer = $("#choicesResponseTimePercentiles");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotResponseTimesPercentiles", "#overviewResponseTimesPercentiles");
        $('#bodyResponseTimePercentiles .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
}

var responseTimeDistributionInfos = {
        data: {"result": {"minY": 1.0, "minX": 0.0, "maxY": 108583.0, "series": [{"data": [[0.0, 108583.0], [600.0, 824.0], [700.0, 552.0], [800.0, 384.0], [900.0, 348.0], [1000.0, 279.0], [1100.0, 252.0], [1200.0, 235.0], [1300.0, 192.0], [1400.0, 178.0], [1500.0, 141.0], [1600.0, 131.0], [1700.0, 110.0], [1800.0, 74.0], [1900.0, 79.0], [2000.0, 40.0], [2100.0, 40.0], [2200.0, 51.0], [2300.0, 42.0], [2400.0, 26.0], [2500.0, 13.0], [2600.0, 13.0], [2700.0, 9.0], [2800.0, 5.0], [2900.0, 5.0], [3000.0, 3.0], [3100.0, 4.0], [3300.0, 4.0], [3200.0, 6.0], [3400.0, 2.0], [3500.0, 6.0], [3700.0, 3.0], [3600.0, 3.0], [3800.0, 1.0], [3900.0, 6.0], [4000.0, 5.0], [4300.0, 2.0], [4100.0, 4.0], [4200.0, 1.0], [4400.0, 17.0], [4600.0, 20.0], [4500.0, 20.0], [4800.0, 55.0], [4700.0, 76.0], [4900.0, 8.0], [5000.0, 5.0], [5100.0, 3.0], [5200.0, 5.0], [5300.0, 3.0], [5600.0, 4.0], [5400.0, 1.0], [5700.0, 1.0], [5900.0, 1.0], [6300.0, 5.0], [6500.0, 3.0], [6400.0, 2.0], [6600.0, 1.0], [6700.0, 4.0], [6800.0, 2.0], [7000.0, 3.0], [7100.0, 1.0], [7200.0, 1.0], [7300.0, 1.0], [7400.0, 1.0], [7600.0, 1.0], [7900.0, 3.0], [7700.0, 1.0], [7800.0, 2.0], [8000.0, 1.0], [8700.0, 1.0], [8400.0, 1.0], [9200.0, 2.0], [8900.0, 1.0], [9900.0, 1.0], [10400.0, 1.0], [11300.0, 1.0], [11800.0, 1.0], [100.0, 37421.0], [200.0, 6536.0], [300.0, 3364.0], [400.0, 2301.0], [500.0, 1292.0]], "isOverall": false, "label": "get_network", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 100, "maxX": 11800.0, "title": "Response Time Distribution"}},
        getOptions: function() {
            var granularity = this.data.result.granularity;
            return {
                legend: {
                    noColumns: 2,
                    show: true,
                    container: '#legendResponseTimeDistribution'
                },
                xaxis:{
                    axisLabel: "Response times in ms",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Number of responses",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                bars : {
                    show: true,
                    barWidth: this.data.result.granularity
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: function(label, xval, yval, flotItem){
                        return yval + " responses for " + label + " were between " + xval + " and " + (xval + granularity) + " ms";
                    }
                }
            };
        },
        createGraph: function() {
            var data = this.data;
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotResponseTimeDistribution"), prepareData(data.result.series, $("#choicesResponseTimeDistribution")), options);
        }

};

// Response time distribution
function refreshResponseTimeDistribution() {
    var infos = responseTimeDistributionInfos;
    prepareSeries(infos.data);
    if(infos.data.result.series.length == 0) {
        setEmptyGraph("#bodyResponseTimeDistribution");
        return;
    }
    if (isGraph($("#flotResponseTimeDistribution"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesResponseTimeDistribution");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        $('#footerResponseTimeDistribution .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};


var syntheticResponseTimeDistributionInfos = {
        data: {"result": {"minY": 1072.0, "minX": 0.0, "ticks": [[0, "Requests having \nresponse time <= 500ms"], [1, "Requests having \nresponse time > 500ms and <= 1,500ms"], [2, "Requests having \nresponse time > 1,500ms"], [3, "Requests in error"]], "maxY": 156657.0, "series": [{"data": [[0.0, 156657.0]], "color": "#9ACD32", "isOverall": false, "label": "Requests having \nresponse time <= 500ms", "isController": false}, {"data": [[1.0, 4488.0]], "color": "yellow", "isOverall": false, "label": "Requests having \nresponse time > 500ms and <= 1,500ms", "isController": false}, {"data": [[2.0, 1072.0]], "color": "orange", "isOverall": false, "label": "Requests having \nresponse time > 1,500ms", "isController": false}, {"data": [[3.0, 1613.0]], "color": "#FF6347", "isOverall": false, "label": "Requests in error", "isController": false}], "supportsControllersDiscrimination": false, "maxX": 3.0, "title": "Synthetic Response Times Distribution"}},
        getOptions: function() {
            return {
                legend: {
                    noColumns: 2,
                    show: true,
                    container: '#legendSyntheticResponseTimeDistribution'
                },
                xaxis:{
                    axisLabel: "Response times ranges",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                    tickLength:0,
                    min:-0.5,
                    max:3.5
                },
                yaxis: {
                    axisLabel: "Number of responses",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                bars : {
                    show: true,
                    align: "center",
                    barWidth: 0.25,
                    fill:.75
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: function(label, xval, yval, flotItem){
                        return yval + " " + label;
                    }
                }
            };
        },
        createGraph: function() {
            var data = this.data;
            var options = this.getOptions();
            prepareOptions(options, data);
            options.xaxis.ticks = data.result.ticks;
            $.plot($("#flotSyntheticResponseTimeDistribution"), prepareData(data.result.series, $("#choicesSyntheticResponseTimeDistribution")), options);
        }

};

// Response time distribution
function refreshSyntheticResponseTimeDistribution() {
    var infos = syntheticResponseTimeDistributionInfos;
    prepareSeries(infos.data, true);
    if (isGraph($("#flotSyntheticResponseTimeDistribution"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesSyntheticResponseTimeDistribution");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        $('#footerSyntheticResponseTimeDistribution .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};

var activeThreadsOverTimeInfos = {
        data: {"result": {"minY": 47.06061253561289, "minX": 1.76757936E12, "maxY": 149.88057580462547, "series": [{"data": [[1.76757942E12, 50.0], [1.76757954E12, 149.88057580462547], [1.76757936E12, 47.06061253561289], [1.76757966E12, 49.99181220789262], [1.76757948E12, 131.21432731508486], [1.7675796E12, 50.0]], "isOverall": false, "label": "성능테스트", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.76757966E12, "title": "Active Threads Over Time"}},
        getOptions: function() {
            return {
                series: {
                    stack: true,
                    lines: {
                        show: true,
                        fill: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getElapsedTimeLabel(this.data.result.granularity),
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Number of active threads",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20
                },
                legend: {
                    noColumns: 6,
                    show: true,
                    container: '#legendActiveThreadsOverTime'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                selection: {
                    mode: 'xy'
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s : At %x there were %y active threads"
                }
            };
        },
        createGraph: function() {
            var data = this.data;
            var dataset = prepareData(data.result.series, $("#choicesActiveThreadsOverTime"));
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotActiveThreadsOverTime"), dataset, options);
            // setup overview
            $.plot($("#overviewActiveThreadsOverTime"), dataset, prepareOverviewOptions(options));
        }
};

// Active Threads Over Time
function refreshActiveThreadsOverTime(fixTimestamps) {
    var infos = activeThreadsOverTimeInfos;
    prepareSeries(infos.data);
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 32400000);
    }
    if(isGraph($("#flotActiveThreadsOverTime"))) {
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesActiveThreadsOverTime");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotActiveThreadsOverTime", "#overviewActiveThreadsOverTime");
        $('#footerActiveThreadsOverTime .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};

var timeVsThreadsInfos = {
        data: {"result": {"minY": 48.0, "minX": 1.0, "maxY": 1553.0, "series": [{"data": [[2.0, 682.6], [3.0, 659.3333333333334], [4.0, 799.0], [5.0, 313.5], [6.0, 1130.3333333333333], [7.0, 849.5], [9.0, 744.6666666666667], [10.0, 1176.6666666666667], [11.0, 835.0], [12.0, 888.0], [13.0, 623.1724137931034], [14.0, 108.54054054054055], [15.0, 126.42857142857143], [16.0, 69.51515151515152], [17.0, 186.82222222222222], [18.0, 82.74576271186439], [19.0, 64.8301886792453], [20.0, 106.14516129032258], [21.0, 320.6951219512195], [22.0, 64.96923076923076], [23.0, 114.6019417475728], [24.0, 87.58333333333339], [25.0, 70.12765957446807], [26.0, 86.77777777777779], [27.0, 81.58196721311478], [28.0, 69.47368421052634], [29.0, 85.5663716814159], [30.0, 73.69642857142857], [31.0, 113.35042735042732], [32.0, 85.12999999999998], [33.0, 95.17431192660551], [34.0, 129.09090909090907], [35.0, 87.23741007194245], [36.0, 86.73134328358212], [37.0, 78.88172043010755], [38.0, 141.34579439252337], [39.0, 128.62500000000003], [40.0, 95.28666666666666], [41.0, 95.09016393442626], [42.0, 82.09868421052634], [43.0, 106.53216374269007], [44.0, 88.5547169811321], [45.0, 69.5], [46.0, 103.82022471910115], [47.0, 274.00000000000017], [48.0, 110.96183206106866], [49.0, 136.9945054945055], [50.0, 98.831157191811], [52.0, 1143.0], [55.0, 1165.0], [54.0, 1449.5], [57.0, 1130.0], [56.0, 1496.0], [58.0, 1153.0], [60.0, 1331.5], [63.0, 1222.0], [62.0, 1370.0], [67.0, 1162.0], [65.0, 1553.0], [64.0, 1516.0], [71.0, 1167.0], [70.0, 1166.0], [69.0, 1434.0], [68.0, 1451.0], [75.0, 856.0], [74.0, 1139.0], [73.0, 439.0], [72.0, 1019.0], [78.0, 1157.0], [76.0, 1145.0], [83.0, 811.0], [82.0, 1156.0], [81.0, 1147.0], [80.0, 1148.0], [86.0, 833.0], [85.0, 818.0], [84.0, 816.0], [91.0, 69.0], [90.0, 1137.0], [89.0, 1156.0], [88.0, 1134.5], [95.0, 178.0], [94.0, 126.0], [93.0, 132.0], [92.0, 130.0], [99.0, 55.5], [97.0, 152.0], [96.0, 199.0], [103.0, 383.0], [102.0, 516.5], [100.0, 232.0], [107.0, 268.0], [106.0, 256.0], [105.0, 356.5], [111.0, 62.0], [110.0, 521.0], [109.0, 300.0], [108.0, 506.0], [114.0, 255.5], [112.0, 255.0], [118.0, 599.0], [117.0, 596.0], [116.0, 155.5], [123.0, 661.0], [122.0, 261.0], [121.0, 152.83333333333334], [126.0, 689.0], [125.0, 261.0], [124.0, 150.5], [135.0, 264.0], [134.0, 74.8], [132.0, 191.0], [131.0, 79.5], [129.0, 200.33333333333334], [142.0, 84.0], [140.0, 109.0], [138.0, 184.5], [137.0, 752.0], [136.0, 112.0], [151.0, 137.5], [150.0, 57.0], [149.0, 430.0], [148.0, 527.1666666666666], [146.0, 416.0], [159.0, 123.5], [158.0, 111.5], [157.0, 85.5], [156.0, 145.0], [155.0, 74.66666666666667], [154.0, 48.0], [152.0, 68.66666666666667], [166.0, 121.0], [165.0, 183.88888888888889], [161.0, 157.0], [175.0, 276.66666666666663], [174.0, 154.66666666666666], [173.0, 155.0], [172.0, 98.0], [171.0, 87.0], [170.0, 111.33333333333333], [169.0, 134.33333333333334], [168.0, 135.0], [183.0, 122.66666666666667], [182.0, 128.14285714285714], [181.0, 134.0], [180.0, 69.5], [179.0, 116.25], [178.0, 73.0], [177.0, 82.5], [176.0, 93.5], [190.0, 243.14726644801073], [189.0, 113.0], [184.0, 87.75], [1.0, 428.0]], "isOverall": false, "label": "get_network", "isController": false}, {"data": [[89.08511872062442, 140.10676921198677]], "isOverall": false, "label": "get_network-Aggregated", "isController": false}], "supportsControllersDiscrimination": true, "maxX": 190.0, "title": "Time VS Threads"}},
        getOptions: function() {
            return {
                series: {
                    lines: {
                        show: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    axisLabel: "Number of active threads",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Average response times in ms",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20
                },
                legend: { noColumns: 2,show: true, container: '#legendTimeVsThreads' },
                selection: {
                    mode: 'xy'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s: At %x.2 active threads, Average response time was %y.2 ms"
                }
            };
        },
        createGraph: function() {
            var data = this.data;
            var dataset = prepareData(data.result.series, $("#choicesTimeVsThreads"));
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotTimesVsThreads"), dataset, options);
            // setup overview
            $.plot($("#overviewTimesVsThreads"), dataset, prepareOverviewOptions(options));
        }
};

// Time vs threads
function refreshTimeVsThreads(){
    var infos = timeVsThreadsInfos;
    prepareSeries(infos.data);
    if(infos.data.result.series.length == 0) {
        setEmptyGraph("#bodyTimeVsThreads");
        return;
    }
    if(isGraph($("#flotTimesVsThreads"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesTimeVsThreads");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotTimesVsThreads", "#overviewTimesVsThreads");
        $('#footerTimeVsThreads .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};

var bytesThroughputOverTimeInfos = {
        data : {"result": {"minY": 98960.6, "minX": 1.76757936E12, "maxY": 1120184.5666666667, "series": [{"data": [[1.76757942E12, 885607.2666666667], [1.76757954E12, 1120184.5666666667], [1.76757936E12, 413716.86666666664], [1.76757966E12, 839224.5166666667], [1.76757948E12, 961452.4666666667], [1.7675796E12, 609057.65]], "isOverall": false, "label": "Bytes received per second", "isController": false}, {"data": [[1.76757942E12, 211750.96666666667], [1.76757954E12, 267836.2833333333], [1.76757936E12, 98960.6], [1.76757966E12, 200580.13333333333], [1.76757948E12, 229943.46666666667], [1.7675796E12, 145686.36666666667]], "isOverall": false, "label": "Bytes sent per second", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.76757966E12, "title": "Bytes Throughput Over Time"}},
        getOptions : function(){
            return {
                series: {
                    lines: {
                        show: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getElapsedTimeLabel(this.data.result.granularity) ,
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Bytes / sec",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: '#legendBytesThroughputOverTime'
                },
                selection: {
                    mode: "xy"
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s at %x was %y"
                }
            };
        },
        createGraph : function() {
            var data = this.data;
            var dataset = prepareData(data.result.series, $("#choicesBytesThroughputOverTime"));
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotBytesThroughputOverTime"), dataset, options);
            // setup overview
            $.plot($("#overviewBytesThroughputOverTime"), dataset, prepareOverviewOptions(options));
        }
};

// Bytes throughput Over Time
function refreshBytesThroughputOverTime(fixTimestamps) {
    var infos = bytesThroughputOverTimeInfos;
    prepareSeries(infos.data);
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 32400000);
    }
    if(isGraph($("#flotBytesThroughputOverTime"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesBytesThroughputOverTime");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotBytesThroughputOverTime", "#overviewBytesThroughputOverTime");
        $('#footerBytesThroughputOverTime .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
}

var responseTimesOverTimeInfos = {
        data: {"result": {"minY": 71.63980742875151, "minX": 1.76757936E12, "maxY": 194.61940961898046, "series": [{"data": [[1.76757942E12, 99.83809333599685], [1.76757954E12, 186.05473828258513], [1.76757936E12, 106.93304843304877], [1.76757966E12, 71.63980742875151], [1.76757948E12, 194.61940961898046], [1.7675796E12, 144.9222990952634]], "isOverall": false, "label": "get_network", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.76757966E12, "title": "Response Time Over Time"}},
        getOptions: function(){
            return {
                series: {
                    lines: {
                        show: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getElapsedTimeLabel(this.data.result.granularity),
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Average response time in ms",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: '#legendResponseTimesOverTime'
                },
                selection: {
                    mode: 'xy'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s : at %x Average response time was %y ms"
                }
            };
        },
        createGraph: function() {
            var data = this.data;
            var dataset = prepareData(data.result.series, $("#choicesResponseTimesOverTime"));
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotResponseTimesOverTime"), dataset, options);
            // setup overview
            $.plot($("#overviewResponseTimesOverTime"), dataset, prepareOverviewOptions(options));
        }
};

// Response Times Over Time
function refreshResponseTimeOverTime(fixTimestamps) {
    var infos = responseTimesOverTimeInfos;
    prepareSeries(infos.data);
    if(infos.data.result.series.length == 0) {
        setEmptyGraph("#bodyResponseTimeOverTime");
        return;
    }
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 32400000);
    }
    if(isGraph($("#flotResponseTimesOverTime"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesResponseTimesOverTime");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotResponseTimesOverTime", "#overviewResponseTimesOverTime");
        $('#footerResponseTimesOverTime .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};

var latenciesOverTimeInfos = {
        data: {"result": {"minY": 71.63471202164713, "minX": 1.76757936E12, "maxY": 194.36232106182604, "series": [{"data": [[1.76757942E12, 99.83213501098376], [1.76757954E12, 186.0339745782788], [1.76757936E12, 106.89316239316211], [1.76757966E12, 71.63471202164713], [1.76757948E12, 194.36232106182604], [1.7675796E12, 144.91620300933744]], "isOverall": false, "label": "get_network", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.76757966E12, "title": "Latencies Over Time"}},
        getOptions: function() {
            return {
                series: {
                    lines: {
                        show: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getElapsedTimeLabel(this.data.result.granularity),
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Average response latencies in ms",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: '#legendLatenciesOverTime'
                },
                selection: {
                    mode: 'xy'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s : at %x Average latency was %y ms"
                }
            };
        },
        createGraph: function () {
            var data = this.data;
            var dataset = prepareData(data.result.series, $("#choicesLatenciesOverTime"));
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotLatenciesOverTime"), dataset, options);
            // setup overview
            $.plot($("#overviewLatenciesOverTime"), dataset, prepareOverviewOptions(options));
        }
};

// Latencies Over Time
function refreshLatenciesOverTime(fixTimestamps) {
    var infos = latenciesOverTimeInfos;
    prepareSeries(infos.data);
    if(infos.data.result.series.length == 0) {
        setEmptyGraph("#bodyLatenciesOverTime");
        return;
    }
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 32400000);
    }
    if(isGraph($("#flotLatenciesOverTime"))) {
        infos.createGraph();
    }else {
        var choiceContainer = $("#choicesLatenciesOverTime");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotLatenciesOverTime", "#overviewLatenciesOverTime");
        $('#footerLatenciesOverTime .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};

var connectTimeOverTimeInfos = {
        data: {"result": {"minY": 0.0, "minX": 1.76757936E12, "maxY": 24.413573245869582, "series": [{"data": [[1.76757942E12, 0.07782437920245072], [1.76757954E12, 0.5405668570225529], [1.76757936E12, 1.0880341880341875], [1.76757966E12, 0.0], [1.76757948E12, 24.413573245869582], [1.7675796E12, 0.30461076975180185]], "isOverall": false, "label": "get_network", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.76757966E12, "title": "Connect Time Over Time"}},
        getOptions: function() {
            return {
                series: {
                    lines: {
                        show: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getConnectTimeLabel(this.data.result.granularity),
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Average Connect Time in ms",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: '#legendConnectTimeOverTime'
                },
                selection: {
                    mode: 'xy'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s : at %x Average connect time was %y ms"
                }
            };
        },
        createGraph: function () {
            var data = this.data;
            var dataset = prepareData(data.result.series, $("#choicesConnectTimeOverTime"));
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotConnectTimeOverTime"), dataset, options);
            // setup overview
            $.plot($("#overviewConnectTimeOverTime"), dataset, prepareOverviewOptions(options));
        }
};

// Connect Time Over Time
function refreshConnectTimeOverTime(fixTimestamps) {
    var infos = connectTimeOverTimeInfos;
    prepareSeries(infos.data);
    if(infos.data.result.series.length == 0) {
        setEmptyGraph("#bodyConnectTimeOverTime");
        return;
    }
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 32400000);
    }
    if(isGraph($("#flotConnectTimeOverTime"))) {
        infos.createGraph();
    }else {
        var choiceContainer = $("#choicesConnectTimeOverTime");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotConnectTimeOverTime", "#overviewConnectTimeOverTime");
        $('#footerConnectTimeOverTime .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};

var responseTimePercentilesOverTimeInfos = {
        data: {"result": {"minY": 28.0, "minX": 1.76757936E12, "maxY": 11898.0, "series": [{"data": [[1.76757942E12, 1198.0], [1.76757954E12, 2586.0], [1.76757936E12, 1973.0], [1.76757966E12, 632.0], [1.76757948E12, 5271.0], [1.7675796E12, 11898.0]], "isOverall": false, "label": "Max", "isController": false}, {"data": [[1.76757942E12, 28.0], [1.76757954E12, 32.0], [1.76757936E12, 32.0], [1.76757966E12, 30.0], [1.76757948E12, 33.0], [1.7675796E12, 31.0]], "isOverall": false, "label": "Min", "isController": false}, {"data": [[1.76757942E12, 126.0], [1.76757954E12, 284.0], [1.76757936E12, 158.10000000000036], [1.76757966E12, 99.0], [1.76757948E12, 457.0], [1.7675796E12, 114.0]], "isOverall": false, "label": "90th percentile", "isController": false}, {"data": [[1.76757942E12, 450.0], [1.76757954E12, 1165.0], [1.76757936E12, 489.22000000000116], [1.76757966E12, 233.0], [1.76757948E12, 2397.0], [1.7675796E12, 2199.9900000000016]], "isOverall": false, "label": "99th percentile", "isController": false}, {"data": [[1.76757942E12, 79.0], [1.76757954E12, 84.0], [1.76757936E12, 88.0], [1.76757966E12, 64.0], [1.76757948E12, 118.0], [1.7675796E12, 68.0]], "isOverall": false, "label": "Median", "isController": false}, {"data": [[1.76757942E12, 154.0], [1.76757954E12, 465.0], [1.76757936E12, 200.0], [1.76757966E12, 131.0], [1.76757948E12, 851.0], [1.7675796E12, 300.0]], "isOverall": false, "label": "95th percentile", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.76757966E12, "title": "Response Time Percentiles Over Time (successful requests only)"}},
        getOptions: function() {
            return {
                series: {
                    lines: {
                        show: true,
                        fill: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getElapsedTimeLabel(this.data.result.granularity),
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Response Time in ms",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: '#legendResponseTimePercentilesOverTime'
                },
                selection: {
                    mode: 'xy'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s : at %x Response time was %y ms"
                }
            };
        },
        createGraph: function () {
            var data = this.data;
            var dataset = prepareData(data.result.series, $("#choicesResponseTimePercentilesOverTime"));
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotResponseTimePercentilesOverTime"), dataset, options);
            // setup overview
            $.plot($("#overviewResponseTimePercentilesOverTime"), dataset, prepareOverviewOptions(options));
        }
};

// Response Time Percentiles Over Time
function refreshResponseTimePercentilesOverTime(fixTimestamps) {
    var infos = responseTimePercentilesOverTimeInfos;
    prepareSeries(infos.data);
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 32400000);
    }
    if(isGraph($("#flotResponseTimePercentilesOverTime"))) {
        infos.createGraph();
    }else {
        var choiceContainer = $("#choicesResponseTimePercentilesOverTime");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotResponseTimePercentilesOverTime", "#overviewResponseTimePercentilesOverTime");
        $('#footerResponseTimePercentilesOverTime .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};


var responseTimeVsRequestInfos = {
    data: {"result": {"minY": 28.0, "minX": 4.0, "maxY": 4746.0, "series": [{"data": [[4.0, 2880.5], [7.0, 3058.0], [9.0, 4611.5], [12.0, 2006.0], [13.0, 4066.0], [17.0, 1813.0], [19.0, 979.0], [23.0, 2150.0], [25.0, 912.0], [28.0, 1195.5], [30.0, 906.0], [31.0, 1344.0], [32.0, 1126.0], [33.0, 1299.0], [34.0, 499.5], [36.0, 1152.0], [41.0, 976.0], [44.0, 829.0], [45.0, 1172.0], [47.0, 1253.0], [49.0, 778.5], [52.0, 1358.0], [55.0, 140.0], [60.0, 615.0], [71.0, 1359.0], [68.0, 374.0], [72.0, 363.0], [85.0, 762.0], [113.0, 71.0], [161.0, 79.0], [266.0, 66.0], [300.0, 82.0], [314.0, 93.0], [316.0, 126.0], [306.0, 81.0], [322.0, 81.0], [345.0, 66.0], [336.0, 116.0], [364.0, 92.0], [360.0, 110.0], [361.0, 85.0], [380.0, 69.0], [372.0, 73.0], [369.0, 101.0], [383.0, 106.0], [397.0, 90.0], [387.0, 95.0], [393.0, 92.0], [390.0, 88.0], [412.0, 99.0], [407.0, 98.0], [405.0, 100.0], [402.0, 271.0], [431.0, 83.0], [425.0, 88.0], [422.0, 108.0], [447.0, 89.0], [440.0, 85.0], [442.0, 100.0], [436.0, 101.0], [432.0, 97.0], [433.0, 93.0], [435.0, 90.0], [439.0, 91.0], [461.0, 88.0], [462.0, 93.0], [454.0, 87.0], [448.0, 94.0], [449.0, 88.0], [463.0, 104.5], [457.0, 104.0], [464.0, 92.0], [466.0, 89.0], [478.0, 98.0], [467.0, 92.0], [489.0, 87.0], [490.0, 98.0], [482.0, 102.0], [488.0, 87.0], [492.0, 87.0], [499.0, 93.0], [508.0, 85.0], [503.0, 79.0], [511.0, 92.0], [500.0, 82.0], [507.0, 96.0], [505.0, 72.0], [498.0, 88.0], [497.0, 86.0], [501.0, 87.0], [509.0, 92.0], [519.0, 92.0], [512.0, 91.5], [531.0, 92.0], [532.0, 69.0], [515.0, 95.5], [518.0, 65.0], [513.0, 75.0], [522.0, 85.0], [523.0, 69.0], [529.0, 76.0], [541.0, 78.0], [521.0, 90.0], [551.0, 88.0], [545.0, 81.0], [569.0, 75.0], [573.0, 75.0], [566.0, 72.0], [556.0, 76.5], [547.0, 82.0], [563.0, 78.0], [546.0, 69.0], [582.0, 74.0], [595.0, 75.0], [596.0, 77.0], [577.0, 73.5], [605.0, 76.0], [594.0, 65.0], [604.0, 77.0], [598.0, 75.5], [584.0, 76.0], [586.0, 84.0], [591.0, 76.0], [590.0, 69.5], [576.0, 80.0], [635.0, 73.0], [624.0, 69.0], [615.0, 72.5], [626.0, 83.0], [632.0, 71.0], [610.0, 77.0], [621.0, 57.0], [611.0, 75.0], [614.0, 75.0], [628.0, 75.0], [627.0, 65.0], [639.0, 79.0], [636.0, 74.0], [643.0, 72.0], [647.0, 75.0], [653.0, 74.0], [641.0, 142.0], [658.0, 64.0], [661.0, 67.5], [660.0, 67.0], [664.0, 64.0], [668.0, 70.0], [659.0, 69.0], [676.0, 71.0], [695.0, 85.0], [690.0, 66.0], [682.0, 88.0], [680.0, 66.0], [684.0, 187.0], [677.0, 86.0], [679.0, 65.0], [683.0, 70.0], [697.0, 66.0], [673.0, 69.0], [688.0, 69.0], [701.0, 66.0], [710.0, 66.0], [706.0, 68.0], [726.0, 133.0], [705.0, 64.0], [716.0, 67.0], [712.0, 63.0], [718.0, 62.0], [720.0, 68.0], [721.0, 70.0], [734.0, 64.0], [733.0, 65.5], [735.0, 62.0], [707.0, 63.5], [708.0, 63.0], [742.0, 104.0], [766.0, 77.0], [761.0, 61.0], [760.0, 63.0], [743.0, 65.0], [763.0, 60.0], [741.0, 190.0], [757.0, 158.0], [748.0, 62.0], [744.0, 57.5], [745.0, 60.0], [738.0, 65.0], [749.0, 64.0], [759.0, 61.0], [767.0, 63.0], [740.0, 60.0], [753.0, 60.0], [754.0, 63.0], [755.0, 61.0], [769.0, 89.0], [772.0, 121.0], [770.0, 63.0], [785.0, 61.0], [773.0, 60.0], [774.0, 62.0], [804.0, 99.0], [806.0, 115.0], [827.0, 191.5], [802.0, 73.0], [811.0, 59.0], [855.0, 104.0], [856.0, 114.0], [842.0, 101.0], [835.0, 136.0], [853.0, 137.5], [840.0, 153.0], [871.0, 142.0], [893.0, 128.0], [884.0, 124.0], [867.0, 106.0], [874.0, 135.0], [866.0, 171.0], [903.0, 121.0], [912.0, 115.0], [919.0, 144.0], [916.0, 120.0], [896.0, 177.0], [909.0, 126.0], [939.0, 152.0], [928.0, 130.0], [949.0, 130.0], [945.0, 143.0], [931.0, 145.0], [947.0, 127.5], [959.0, 140.0], [929.0, 170.0], [977.0, 136.0], [982.0, 137.0], [1016.0, 145.0], [1015.0, 157.0], [1079.0, 154.0]], "isOverall": false, "label": "Successes", "isController": false}, {"data": [[7.0, 2428.0], [9.0, 1858.0], [12.0, 2978.0], [25.0, 937.0], [30.0, 1859.0], [31.0, 414.5], [33.0, 437.0], [36.0, 292.0], [44.0, 2070.0], [52.0, 806.0], [60.0, 2524.0], [68.0, 82.0], [85.0, 70.0], [113.0, 40.0], [161.0, 59.5], [266.0, 53.0], [300.0, 40.5], [314.0, 36.0], [316.0, 51.0], [306.0, 38.0], [322.0, 44.0], [345.0, 37.0], [336.0, 35.0], [364.0, 36.0], [360.0, 66.0], [361.0, 53.0], [380.0, 31.5], [372.0, 38.0], [369.0, 64.0], [383.0, 47.0], [397.0, 46.0], [387.0, 40.5], [393.0, 49.0], [390.0, 96.5], [412.0, 66.5], [407.0, 44.0], [405.0, 63.0], [402.0, 4746.0], [431.0, 35.0], [425.0, 36.5], [422.0, 62.0], [447.0, 105.0], [440.0, 100.0], [442.0, 62.5], [436.0, 51.0], [432.0, 62.0], [433.0, 48.0], [435.0, 36.5], [439.0, 79.5], [461.0, 37.0], [462.0, 63.0], [454.0, 48.0], [448.0, 44.0], [449.0, 51.5], [463.0, 51.0], [457.0, 55.0], [464.0, 48.0], [466.0, 53.0], [478.0, 83.0], [467.0, 42.5], [489.0, 66.5], [490.0, 64.0], [482.0, 49.0], [488.0, 45.0], [492.0, 41.0], [499.0, 63.0], [508.0, 47.0], [503.0, 44.0], [511.0, 54.0], [500.0, 47.0], [507.0, 65.0], [505.0, 34.0], [498.0, 52.0], [497.0, 50.0], [501.0, 41.0], [509.0, 44.0], [519.0, 53.5], [512.0, 50.5], [531.0, 47.0], [532.0, 34.0], [515.0, 48.0], [518.0, 38.5], [513.0, 47.5], [522.0, 50.5], [523.0, 42.0], [529.0, 44.0], [541.0, 36.0], [521.0, 50.5], [551.0, 47.0], [545.0, 44.0], [569.0, 43.5], [573.0, 44.0], [566.0, 36.0], [556.0, 56.0], [547.0, 49.0], [563.0, 39.0], [546.0, 38.0], [582.0, 50.0], [595.0, 40.0], [596.0, 46.0], [577.0, 37.0], [605.0, 45.0], [594.0, 29.0], [604.0, 46.0], [598.0, 42.0], [584.0, 42.0], [586.0, 39.0], [591.0, 42.0], [590.0, 48.5], [576.0, 45.0], [635.0, 56.0], [624.0, 37.0], [615.0, 37.0], [626.0, 63.0], [632.0, 33.0], [610.0, 36.0], [621.0, 41.0], [611.0, 44.0], [614.0, 39.0], [628.0, 46.5], [627.0, 32.0], [639.0, 46.0], [636.0, 44.0], [643.0, 45.0], [647.0, 43.0], [653.0, 38.0], [641.0, 147.0], [658.0, 59.0], [661.0, 38.0], [660.0, 35.5], [664.0, 28.5], [668.0, 32.0], [659.0, 36.0], [676.0, 39.5], [695.0, 58.0], [690.0, 43.0], [682.0, 45.0], [680.0, 33.0], [684.0, 77.0], [677.0, 55.5], [679.0, 33.0], [683.0, 44.0], [697.0, 39.0], [673.0, 43.0], [688.0, 43.5], [701.0, 49.0], [710.0, 35.0], [706.0, 39.0], [726.0, 108.5], [705.0, 32.0], [716.0, 42.0], [712.0, 28.0], [718.0, 28.0], [720.0, 32.0], [721.0, 31.0], [734.0, 30.0], [733.0, 35.0], [735.0, 33.0], [707.0, 34.0], [708.0, 28.5], [742.0, 71.0], [766.0, 36.0], [761.0, 28.0], [760.0, 36.5], [743.0, 29.0], [763.0, 33.0], [741.0, 191.5], [757.0, 352.0], [748.0, 38.0], [744.0, 36.5], [745.0, 31.5], [738.0, 37.0], [749.0, 36.5], [759.0, 29.0], [767.0, 38.5], [740.0, 35.5], [753.0, 36.5], [754.0, 34.0], [755.0, 33.0], [769.0, 65.0], [772.0, 48.0], [770.0, 36.5], [785.0, 36.0], [773.0, 32.5], [774.0, 30.0], [804.0, 73.0], [806.0, 56.0], [827.0, 151.0], [802.0, 56.0], [811.0, 35.0], [855.0, 69.0], [856.0, 81.0], [842.0, 52.5], [835.0, 85.5], [853.0, 57.0], [840.0, 104.0], [871.0, 100.0], [893.0, 75.0], [884.0, 91.0], [867.0, 79.5], [874.0, 87.0], [866.0, 111.0], [903.0, 98.5], [912.0, 77.0], [919.0, 70.0], [916.0, 61.5], [896.0, 139.0], [909.0, 73.0], [939.0, 86.0], [928.0, 74.0], [949.0, 70.0], [945.0, 84.0], [931.0, 117.0], [947.0, 63.0], [959.0, 77.0], [929.0, 76.0], [977.0, 114.0], [982.0, 100.0], [1016.0, 122.0], [1015.0, 93.0], [1079.0, 83.5]], "isOverall": false, "label": "Failures", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 1000, "maxX": 1079.0, "title": "Response Time Vs Request"}},
    getOptions: function() {
        return {
            series: {
                lines: {
                    show: false
                },
                points: {
                    show: true
                }
            },
            xaxis: {
                axisLabel: "Global number of requests per second",
                axisLabelUseCanvas: true,
                axisLabelFontSizePixels: 12,
                axisLabelFontFamily: 'Verdana, Arial',
                axisLabelPadding: 20,
            },
            yaxis: {
                axisLabel: "Median Response Time in ms",
                axisLabelUseCanvas: true,
                axisLabelFontSizePixels: 12,
                axisLabelFontFamily: 'Verdana, Arial',
                axisLabelPadding: 20,
            },
            legend: {
                noColumns: 2,
                show: true,
                container: '#legendResponseTimeVsRequest'
            },
            selection: {
                mode: 'xy'
            },
            grid: {
                hoverable: true // IMPORTANT! this is needed for tooltip to work
            },
            tooltip: true,
            tooltipOpts: {
                content: "%s : Median response time at %x req/s was %y ms"
            },
            colors: ["#9ACD32", "#FF6347"]
        };
    },
    createGraph: function () {
        var data = this.data;
        var dataset = prepareData(data.result.series, $("#choicesResponseTimeVsRequest"));
        var options = this.getOptions();
        prepareOptions(options, data);
        $.plot($("#flotResponseTimeVsRequest"), dataset, options);
        // setup overview
        $.plot($("#overviewResponseTimeVsRequest"), dataset, prepareOverviewOptions(options));

    }
};

// Response Time vs Request
function refreshResponseTimeVsRequest() {
    var infos = responseTimeVsRequestInfos;
    prepareSeries(infos.data);
    if (isGraph($("#flotResponseTimeVsRequest"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesResponseTimeVsRequest");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotResponseTimeVsRequest", "#overviewResponseTimeVsRequest");
        $('#footerResponseRimeVsRequest .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};


var latenciesVsRequestInfos = {
    data: {"result": {"minY": 28.0, "minX": 4.0, "maxY": 4700.0, "series": [{"data": [[4.0, 2880.5], [7.0, 3058.0], [9.0, 4611.5], [12.0, 2006.0], [13.0, 4066.0], [17.0, 1813.0], [19.0, 979.0], [23.0, 2150.0], [25.0, 912.0], [28.0, 1195.5], [30.0, 906.0], [31.0, 1344.0], [32.0, 1126.0], [33.0, 1299.0], [34.0, 499.5], [36.0, 1152.0], [41.0, 976.0], [44.0, 829.0], [45.0, 1172.0], [47.0, 1253.0], [49.0, 778.5], [52.0, 1358.0], [55.0, 140.0], [60.0, 615.0], [71.0, 1359.0], [68.0, 374.0], [72.0, 363.0], [85.0, 762.0], [113.0, 71.0], [161.0, 79.0], [266.0, 65.5], [300.0, 82.0], [314.0, 93.0], [316.0, 126.0], [306.0, 81.0], [322.0, 81.0], [345.0, 66.0], [336.0, 116.0], [364.0, 92.0], [360.0, 110.0], [361.0, 85.0], [380.0, 69.0], [372.0, 73.0], [369.0, 101.0], [383.0, 106.0], [397.0, 90.0], [387.0, 95.0], [393.0, 92.0], [390.0, 88.0], [412.0, 99.0], [407.0, 98.0], [405.0, 100.0], [402.0, 270.0], [431.0, 83.0], [425.0, 88.0], [422.0, 108.0], [447.0, 89.0], [440.0, 85.0], [442.0, 100.0], [436.0, 101.0], [432.0, 97.0], [433.0, 93.0], [435.0, 90.0], [439.0, 91.0], [461.0, 88.0], [462.0, 93.0], [454.0, 87.0], [448.0, 94.0], [449.0, 88.0], [463.0, 104.5], [457.0, 104.0], [464.0, 92.0], [466.0, 89.0], [478.0, 98.0], [467.0, 92.0], [489.0, 87.0], [490.0, 98.0], [482.0, 102.0], [488.0, 87.0], [492.0, 87.0], [499.0, 93.0], [508.0, 85.0], [503.0, 79.0], [511.0, 92.0], [500.0, 82.0], [507.0, 96.0], [505.0, 72.0], [498.0, 88.0], [497.0, 86.0], [501.0, 87.0], [509.0, 92.0], [519.0, 92.0], [512.0, 91.5], [531.0, 92.0], [532.0, 69.0], [515.0, 95.5], [518.0, 65.0], [513.0, 75.0], [522.0, 85.0], [523.0, 69.0], [529.0, 76.0], [541.0, 78.0], [521.0, 90.0], [551.0, 88.0], [545.0, 81.0], [569.0, 75.0], [573.0, 75.0], [566.0, 72.0], [556.0, 76.5], [547.0, 82.0], [563.0, 78.0], [546.0, 69.0], [582.0, 74.0], [595.0, 75.0], [596.0, 77.0], [577.0, 73.0], [605.0, 76.0], [594.0, 65.0], [604.0, 77.0], [598.0, 75.5], [584.0, 76.0], [586.0, 84.0], [591.0, 76.0], [590.0, 69.5], [576.0, 80.0], [635.0, 73.0], [624.0, 69.0], [615.0, 72.5], [626.0, 83.0], [632.0, 71.0], [610.0, 77.0], [621.0, 57.0], [611.0, 75.0], [614.0, 75.0], [628.0, 75.0], [627.0, 65.0], [639.0, 79.0], [636.0, 74.0], [643.0, 72.0], [647.0, 75.0], [653.0, 74.0], [641.0, 142.0], [658.0, 64.0], [661.0, 67.5], [660.0, 67.0], [664.0, 64.0], [668.0, 70.0], [659.0, 69.0], [676.0, 71.0], [695.0, 85.0], [690.0, 66.0], [682.0, 88.0], [680.0, 66.0], [684.0, 187.0], [677.0, 86.0], [679.0, 65.0], [683.0, 70.0], [697.0, 66.0], [673.0, 69.0], [688.0, 69.0], [701.0, 66.0], [710.0, 66.0], [706.0, 68.0], [726.0, 133.0], [705.0, 64.0], [716.0, 67.0], [712.0, 63.0], [718.0, 62.0], [720.0, 68.0], [721.0, 70.0], [734.0, 64.0], [733.0, 65.5], [735.0, 62.0], [707.0, 63.5], [708.0, 63.0], [742.0, 104.0], [766.0, 77.0], [761.0, 61.0], [760.0, 63.0], [743.0, 65.0], [763.0, 60.0], [741.0, 190.0], [757.0, 158.0], [748.0, 62.0], [744.0, 57.5], [745.0, 60.0], [738.0, 65.0], [749.0, 64.0], [759.0, 61.0], [767.0, 63.0], [740.0, 60.0], [753.0, 60.0], [754.0, 63.0], [755.0, 61.0], [769.0, 89.0], [772.0, 121.0], [770.0, 63.0], [785.0, 61.0], [773.0, 60.0], [774.0, 62.0], [804.0, 99.0], [806.0, 115.0], [827.0, 191.5], [802.0, 73.0], [811.0, 59.0], [855.0, 104.0], [856.0, 114.0], [842.0, 101.0], [835.0, 136.0], [853.0, 137.5], [840.0, 153.0], [871.0, 142.0], [893.0, 128.0], [884.0, 124.0], [867.0, 106.0], [874.0, 135.0], [866.0, 171.0], [903.0, 121.0], [912.0, 115.0], [919.0, 144.0], [916.0, 120.0], [896.0, 177.0], [909.0, 126.0], [939.0, 152.0], [928.0, 130.0], [949.0, 130.0], [945.0, 143.0], [931.0, 145.0], [947.0, 127.5], [959.0, 140.0], [929.0, 170.0], [977.0, 136.0], [982.0, 137.0], [1016.0, 145.0], [1015.0, 157.0], [1079.0, 154.0]], "isOverall": false, "label": "Successes", "isController": false}, {"data": [[7.0, 2428.0], [9.0, 1858.0], [12.0, 2978.0], [25.0, 937.0], [30.0, 1859.0], [31.0, 414.5], [33.0, 437.0], [36.0, 292.0], [44.0, 2070.0], [52.0, 805.0], [60.0, 2524.0], [68.0, 82.0], [85.0, 70.0], [113.0, 39.5], [161.0, 59.5], [266.0, 53.0], [300.0, 40.5], [314.0, 36.0], [316.0, 51.0], [306.0, 38.0], [322.0, 44.0], [345.0, 37.0], [336.0, 35.0], [364.0, 36.0], [360.0, 66.0], [361.0, 53.0], [380.0, 31.5], [372.0, 38.0], [369.0, 64.0], [383.0, 47.0], [397.0, 46.0], [387.0, 40.5], [393.0, 49.0], [390.0, 96.5], [412.0, 66.5], [407.0, 44.0], [405.0, 63.0], [402.0, 4700.0], [431.0, 35.0], [425.0, 36.5], [422.0, 62.0], [447.0, 105.0], [440.0, 100.0], [442.0, 62.5], [436.0, 51.0], [432.0, 62.0], [433.0, 48.0], [435.0, 36.5], [439.0, 79.5], [461.0, 37.0], [462.0, 63.0], [454.0, 48.0], [448.0, 44.0], [449.0, 51.5], [463.0, 51.0], [457.0, 55.0], [464.0, 48.0], [466.0, 53.0], [478.0, 83.0], [467.0, 42.5], [489.0, 66.5], [490.0, 64.0], [482.0, 49.0], [488.0, 45.0], [492.0, 41.0], [499.0, 63.0], [508.0, 47.0], [503.0, 44.0], [511.0, 54.0], [500.0, 47.0], [507.0, 65.0], [505.0, 34.0], [498.0, 52.0], [497.0, 50.0], [501.0, 41.0], [509.0, 44.0], [519.0, 53.5], [512.0, 50.5], [531.0, 47.0], [532.0, 34.0], [515.0, 48.0], [518.0, 38.5], [513.0, 47.5], [522.0, 50.5], [523.0, 42.0], [529.0, 44.0], [541.0, 36.0], [521.0, 50.5], [551.0, 47.0], [545.0, 44.0], [569.0, 43.5], [573.0, 44.0], [566.0, 36.0], [556.0, 56.0], [547.0, 49.0], [563.0, 39.0], [546.0, 38.0], [582.0, 50.0], [595.0, 40.0], [596.0, 46.0], [577.0, 37.0], [605.0, 45.0], [594.0, 29.0], [604.0, 46.0], [598.0, 41.5], [584.0, 42.0], [586.0, 39.0], [591.0, 42.0], [590.0, 48.5], [576.0, 45.0], [635.0, 56.0], [624.0, 37.0], [615.0, 37.0], [626.0, 63.0], [632.0, 33.0], [610.0, 36.0], [621.0, 41.0], [611.0, 44.0], [614.0, 39.0], [628.0, 46.5], [627.0, 32.0], [639.0, 46.0], [636.0, 44.0], [643.0, 45.0], [647.0, 43.0], [653.0, 38.0], [641.0, 147.0], [658.0, 58.5], [661.0, 38.0], [660.0, 35.5], [664.0, 28.5], [668.0, 32.0], [659.0, 36.0], [676.0, 39.5], [695.0, 58.0], [690.0, 43.0], [682.0, 45.0], [680.0, 33.0], [684.0, 77.0], [677.0, 55.5], [679.0, 33.0], [683.0, 44.0], [697.0, 39.0], [673.0, 43.0], [688.0, 43.5], [701.0, 49.0], [710.0, 35.0], [706.0, 39.0], [726.0, 108.5], [705.0, 32.0], [716.0, 42.0], [712.0, 28.0], [718.0, 28.0], [720.0, 32.0], [721.0, 31.0], [734.0, 30.0], [733.0, 35.0], [735.0, 33.0], [707.0, 34.0], [708.0, 28.5], [742.0, 71.0], [766.0, 36.0], [761.0, 28.0], [760.0, 36.5], [743.0, 29.0], [763.0, 33.0], [741.0, 191.5], [757.0, 352.0], [748.0, 38.0], [744.0, 36.5], [745.0, 31.5], [738.0, 37.0], [749.0, 36.5], [759.0, 29.0], [767.0, 38.5], [740.0, 35.5], [753.0, 36.5], [754.0, 34.0], [755.0, 33.0], [769.0, 65.0], [772.0, 48.0], [770.0, 36.5], [785.0, 36.0], [773.0, 32.5], [774.0, 30.0], [804.0, 73.0], [806.0, 56.0], [827.0, 151.0], [802.0, 56.0], [811.0, 35.0], [855.0, 69.0], [856.0, 81.0], [842.0, 52.5], [835.0, 85.5], [853.0, 57.0], [840.0, 104.0], [871.0, 100.0], [893.0, 75.0], [884.0, 91.0], [867.0, 79.5], [874.0, 87.0], [866.0, 111.0], [903.0, 98.5], [912.0, 77.0], [919.0, 70.0], [916.0, 61.5], [896.0, 139.0], [909.0, 73.0], [939.0, 86.0], [928.0, 74.0], [949.0, 70.0], [945.0, 84.0], [931.0, 117.0], [947.0, 63.0], [959.0, 77.0], [929.0, 76.0], [977.0, 114.0], [982.0, 100.0], [1016.0, 122.0], [1015.0, 93.0], [1079.0, 83.5]], "isOverall": false, "label": "Failures", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 1000, "maxX": 1079.0, "title": "Latencies Vs Request"}},
    getOptions: function() {
        return{
            series: {
                lines: {
                    show: false
                },
                points: {
                    show: true
                }
            },
            xaxis: {
                axisLabel: "Global number of requests per second",
                axisLabelUseCanvas: true,
                axisLabelFontSizePixels: 12,
                axisLabelFontFamily: 'Verdana, Arial',
                axisLabelPadding: 20,
            },
            yaxis: {
                axisLabel: "Median Latency in ms",
                axisLabelUseCanvas: true,
                axisLabelFontSizePixels: 12,
                axisLabelFontFamily: 'Verdana, Arial',
                axisLabelPadding: 20,
            },
            legend: { noColumns: 2,show: true, container: '#legendLatencyVsRequest' },
            selection: {
                mode: 'xy'
            },
            grid: {
                hoverable: true // IMPORTANT! this is needed for tooltip to work
            },
            tooltip: true,
            tooltipOpts: {
                content: "%s : Median Latency time at %x req/s was %y ms"
            },
            colors: ["#9ACD32", "#FF6347"]
        };
    },
    createGraph: function () {
        var data = this.data;
        var dataset = prepareData(data.result.series, $("#choicesLatencyVsRequest"));
        var options = this.getOptions();
        prepareOptions(options, data);
        $.plot($("#flotLatenciesVsRequest"), dataset, options);
        // setup overview
        $.plot($("#overviewLatenciesVsRequest"), dataset, prepareOverviewOptions(options));
    }
};

// Latencies vs Request
function refreshLatenciesVsRequest() {
        var infos = latenciesVsRequestInfos;
        prepareSeries(infos.data);
        if(isGraph($("#flotLatenciesVsRequest"))){
            infos.createGraph();
        }else{
            var choiceContainer = $("#choicesLatencyVsRequest");
            createLegend(choiceContainer, infos);
            infos.createGraph();
            setGraphZoomable("#flotLatenciesVsRequest", "#overviewLatenciesVsRequest");
            $('#footerLatenciesVsRequest .legendColorBox > div').each(function(i){
                $(this).clone().prependTo(choiceContainer.find("li").eq(i));
            });
        }
};

var hitsPerSecondInfos = {
        data: {"result": {"minY": 234.83333333333334, "minX": 1.76757936E12, "maxY": 630.9833333333333, "series": [{"data": [[1.76757942E12, 500.7], [1.76757954E12, 630.9833333333333], [1.76757936E12, 234.83333333333334], [1.76757966E12, 473.45], [1.76757948E12, 546.05], [1.7675796E12, 344.48333333333335]], "isOverall": false, "label": "hitsPerSecond", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.76757966E12, "title": "Hits Per Second"}},
        getOptions: function() {
            return {
                series: {
                    lines: {
                        show: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getElapsedTimeLabel(this.data.result.granularity),
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Number of hits / sec",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: "#legendHitsPerSecond"
                },
                selection: {
                    mode : 'xy'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s at %x was %y.2 hits/sec"
                }
            };
        },
        createGraph: function createGraph() {
            var data = this.data;
            var dataset = prepareData(data.result.series, $("#choicesHitsPerSecond"));
            var options = this.getOptions();
            prepareOptions(options, data);
            $.plot($("#flotHitsPerSecond"), dataset, options);
            // setup overview
            $.plot($("#overviewHitsPerSecond"), dataset, prepareOverviewOptions(options));
        }
};

// Hits per second
function refreshHitsPerSecond(fixTimestamps) {
    var infos = hitsPerSecondInfos;
    prepareSeries(infos.data);
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 32400000);
    }
    if (isGraph($("#flotHitsPerSecond"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesHitsPerSecond");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotHitsPerSecond", "#overviewHitsPerSecond");
        $('#footerHitsPerSecond .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
}

var codesPerSecondInfos = {
        data: {"result": {"minY": 0.11666666666666667, "minX": 1.76757936E12, "maxY": 627.0, "series": [{"data": [[1.76757942E12, 495.5], [1.76757954E12, 627.0], [1.76757936E12, 231.46666666666667], [1.76757966E12, 470.1166666666667], [1.76757948E12, 538.5166666666667], [1.7675796E12, 341.01666666666665]], "isOverall": false, "label": "200", "isController": false}, {"data": [[1.76757942E12, 5.2], [1.76757954E12, 6.316666666666666], [1.76757936E12, 2.533333333333333], [1.76757966E12, 4.166666666666667], [1.76757948E12, 5.2], [1.7675796E12, 3.35]], "isOverall": false, "label": "422", "isController": false}, {"data": [[1.7675796E12, 0.11666666666666667]], "isOverall": false, "label": "500", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.76757966E12, "title": "Codes Per Second"}},
        getOptions: function(){
            return {
                series: {
                    lines: {
                        show: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getElapsedTimeLabel(this.data.result.granularity),
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Number of responses / sec",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: "#legendCodesPerSecond"
                },
                selection: {
                    mode: 'xy'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "Number of Response Codes %s at %x was %y.2 responses / sec"
                }
            };
        },
    createGraph: function() {
        var data = this.data;
        var dataset = prepareData(data.result.series, $("#choicesCodesPerSecond"));
        var options = this.getOptions();
        prepareOptions(options, data);
        $.plot($("#flotCodesPerSecond"), dataset, options);
        // setup overview
        $.plot($("#overviewCodesPerSecond"), dataset, prepareOverviewOptions(options));
    }
};

// Codes per second
function refreshCodesPerSecond(fixTimestamps) {
    var infos = codesPerSecondInfos;
    prepareSeries(infos.data);
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 32400000);
    }
    if(isGraph($("#flotCodesPerSecond"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesCodesPerSecond");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotCodesPerSecond", "#overviewCodesPerSecond");
        $('#footerCodesPerSecond .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};

var transactionsPerSecondInfos = {
        data: {"result": {"minY": 2.533333333333333, "minX": 1.76757936E12, "maxY": 627.0, "series": [{"data": [[1.76757942E12, 495.5], [1.76757954E12, 627.0], [1.76757936E12, 231.46666666666667], [1.76757966E12, 470.1166666666667], [1.76757948E12, 538.5166666666667], [1.7675796E12, 341.01666666666665]], "isOverall": false, "label": "get_network-success", "isController": false}, {"data": [[1.76757942E12, 5.2], [1.76757954E12, 6.316666666666666], [1.76757936E12, 2.533333333333333], [1.76757966E12, 4.166666666666667], [1.76757948E12, 5.2], [1.7675796E12, 3.466666666666667]], "isOverall": false, "label": "get_network-failure", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.76757966E12, "title": "Transactions Per Second"}},
        getOptions: function(){
            return {
                series: {
                    lines: {
                        show: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getElapsedTimeLabel(this.data.result.granularity),
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Number of transactions / sec",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: "#legendTransactionsPerSecond"
                },
                selection: {
                    mode: 'xy'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s at %x was %y transactions / sec"
                }
            };
        },
    createGraph: function () {
        var data = this.data;
        var dataset = prepareData(data.result.series, $("#choicesTransactionsPerSecond"));
        var options = this.getOptions();
        prepareOptions(options, data);
        $.plot($("#flotTransactionsPerSecond"), dataset, options);
        // setup overview
        $.plot($("#overviewTransactionsPerSecond"), dataset, prepareOverviewOptions(options));
    }
};

// Transactions per second
function refreshTransactionsPerSecond(fixTimestamps) {
    var infos = transactionsPerSecondInfos;
    prepareSeries(infos.data);
    if(infos.data.result.series.length == 0) {
        setEmptyGraph("#bodyTransactionsPerSecond");
        return;
    }
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 32400000);
    }
    if(isGraph($("#flotTransactionsPerSecond"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesTransactionsPerSecond");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotTransactionsPerSecond", "#overviewTransactionsPerSecond");
        $('#footerTransactionsPerSecond .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};

var totalTPSInfos = {
        data: {"result": {"minY": 2.533333333333333, "minX": 1.76757936E12, "maxY": 627.0, "series": [{"data": [[1.76757942E12, 495.5], [1.76757954E12, 627.0], [1.76757936E12, 231.46666666666667], [1.76757966E12, 470.1166666666667], [1.76757948E12, 538.5166666666667], [1.7675796E12, 341.01666666666665]], "isOverall": false, "label": "Transaction-success", "isController": false}, {"data": [[1.76757942E12, 5.2], [1.76757954E12, 6.316666666666666], [1.76757936E12, 2.533333333333333], [1.76757966E12, 4.166666666666667], [1.76757948E12, 5.2], [1.7675796E12, 3.466666666666667]], "isOverall": false, "label": "Transaction-failure", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.76757966E12, "title": "Total Transactions Per Second"}},
        getOptions: function(){
            return {
                series: {
                    lines: {
                        show: true
                    },
                    points: {
                        show: true
                    }
                },
                xaxis: {
                    mode: "time",
                    timeformat: getTimeFormat(this.data.result.granularity),
                    axisLabel: getElapsedTimeLabel(this.data.result.granularity),
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20,
                },
                yaxis: {
                    axisLabel: "Number of transactions / sec",
                    axisLabelUseCanvas: true,
                    axisLabelFontSizePixels: 12,
                    axisLabelFontFamily: 'Verdana, Arial',
                    axisLabelPadding: 20
                },
                legend: {
                    noColumns: 2,
                    show: true,
                    container: "#legendTotalTPS"
                },
                selection: {
                    mode: 'xy'
                },
                grid: {
                    hoverable: true // IMPORTANT! this is needed for tooltip to
                                    // work
                },
                tooltip: true,
                tooltipOpts: {
                    content: "%s at %x was %y transactions / sec"
                },
                colors: ["#9ACD32", "#FF6347"]
            };
        },
    createGraph: function () {
        var data = this.data;
        var dataset = prepareData(data.result.series, $("#choicesTotalTPS"));
        var options = this.getOptions();
        prepareOptions(options, data);
        $.plot($("#flotTotalTPS"), dataset, options);
        // setup overview
        $.plot($("#overviewTotalTPS"), dataset, prepareOverviewOptions(options));
    }
};

// Total Transactions per second
function refreshTotalTPS(fixTimestamps) {
    var infos = totalTPSInfos;
    // We want to ignore seriesFilter
    prepareSeries(infos.data, false, true);
    if(fixTimestamps) {
        fixTimeStamps(infos.data.result.series, 32400000);
    }
    if(isGraph($("#flotTotalTPS"))){
        infos.createGraph();
    }else{
        var choiceContainer = $("#choicesTotalTPS");
        createLegend(choiceContainer, infos);
        infos.createGraph();
        setGraphZoomable("#flotTotalTPS", "#overviewTotalTPS");
        $('#footerTotalTPS .legendColorBox > div').each(function(i){
            $(this).clone().prependTo(choiceContainer.find("li").eq(i));
        });
    }
};

// Collapse the graph matching the specified DOM element depending the collapsed
// status
function collapse(elem, collapsed){
    if(collapsed){
        $(elem).parent().find(".fa-chevron-up").removeClass("fa-chevron-up").addClass("fa-chevron-down");
    } else {
        $(elem).parent().find(".fa-chevron-down").removeClass("fa-chevron-down").addClass("fa-chevron-up");
        if (elem.id == "bodyBytesThroughputOverTime") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshBytesThroughputOverTime(true);
            }
            document.location.href="#bytesThroughputOverTime";
        } else if (elem.id == "bodyLatenciesOverTime") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshLatenciesOverTime(true);
            }
            document.location.href="#latenciesOverTime";
        } else if (elem.id == "bodyCustomGraph") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshCustomGraph(true);
            }
            document.location.href="#responseCustomGraph";
        } else if (elem.id == "bodyConnectTimeOverTime") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshConnectTimeOverTime(true);
            }
            document.location.href="#connectTimeOverTime";
        } else if (elem.id == "bodyResponseTimePercentilesOverTime") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshResponseTimePercentilesOverTime(true);
            }
            document.location.href="#responseTimePercentilesOverTime";
        } else if (elem.id == "bodyResponseTimeDistribution") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshResponseTimeDistribution();
            }
            document.location.href="#responseTimeDistribution" ;
        } else if (elem.id == "bodySyntheticResponseTimeDistribution") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshSyntheticResponseTimeDistribution();
            }
            document.location.href="#syntheticResponseTimeDistribution" ;
        } else if (elem.id == "bodyActiveThreadsOverTime") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshActiveThreadsOverTime(true);
            }
            document.location.href="#activeThreadsOverTime";
        } else if (elem.id == "bodyTimeVsThreads") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshTimeVsThreads();
            }
            document.location.href="#timeVsThreads" ;
        } else if (elem.id == "bodyCodesPerSecond") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshCodesPerSecond(true);
            }
            document.location.href="#codesPerSecond";
        } else if (elem.id == "bodyTransactionsPerSecond") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshTransactionsPerSecond(true);
            }
            document.location.href="#transactionsPerSecond";
        } else if (elem.id == "bodyTotalTPS") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshTotalTPS(true);
            }
            document.location.href="#totalTPS";
        } else if (elem.id == "bodyResponseTimeVsRequest") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshResponseTimeVsRequest();
            }
            document.location.href="#responseTimeVsRequest";
        } else if (elem.id == "bodyLatenciesVsRequest") {
            if (isGraph($(elem).find('.flot-chart-content')) == false) {
                refreshLatenciesVsRequest();
            }
            document.location.href="#latencyVsRequest";
        }
    }
}

/*
 * Activates or deactivates all series of the specified graph (represented by id parameter)
 * depending on checked argument.
 */
function toggleAll(id, checked){
    var placeholder = document.getElementById(id);

    var cases = $(placeholder).find(':checkbox');
    cases.prop('checked', checked);
    $(cases).parent().children().children().toggleClass("legend-disabled", !checked);

    var choiceContainer;
    if ( id == "choicesBytesThroughputOverTime"){
        choiceContainer = $("#choicesBytesThroughputOverTime");
        refreshBytesThroughputOverTime(false);
    } else if(id == "choicesResponseTimesOverTime"){
        choiceContainer = $("#choicesResponseTimesOverTime");
        refreshResponseTimeOverTime(false);
    }else if(id == "choicesResponseCustomGraph"){
        choiceContainer = $("#choicesResponseCustomGraph");
        refreshCustomGraph(false);
    } else if ( id == "choicesLatenciesOverTime"){
        choiceContainer = $("#choicesLatenciesOverTime");
        refreshLatenciesOverTime(false);
    } else if ( id == "choicesConnectTimeOverTime"){
        choiceContainer = $("#choicesConnectTimeOverTime");
        refreshConnectTimeOverTime(false);
    } else if ( id == "choicesResponseTimePercentilesOverTime"){
        choiceContainer = $("#choicesResponseTimePercentilesOverTime");
        refreshResponseTimePercentilesOverTime(false);
    } else if ( id == "choicesResponseTimePercentiles"){
        choiceContainer = $("#choicesResponseTimePercentiles");
        refreshResponseTimePercentiles();
    } else if(id == "choicesActiveThreadsOverTime"){
        choiceContainer = $("#choicesActiveThreadsOverTime");
        refreshActiveThreadsOverTime(false);
    } else if ( id == "choicesTimeVsThreads"){
        choiceContainer = $("#choicesTimeVsThreads");
        refreshTimeVsThreads();
    } else if ( id == "choicesSyntheticResponseTimeDistribution"){
        choiceContainer = $("#choicesSyntheticResponseTimeDistribution");
        refreshSyntheticResponseTimeDistribution();
    } else if ( id == "choicesResponseTimeDistribution"){
        choiceContainer = $("#choicesResponseTimeDistribution");
        refreshResponseTimeDistribution();
    } else if ( id == "choicesHitsPerSecond"){
        choiceContainer = $("#choicesHitsPerSecond");
        refreshHitsPerSecond(false);
    } else if(id == "choicesCodesPerSecond"){
        choiceContainer = $("#choicesCodesPerSecond");
        refreshCodesPerSecond(false);
    } else if ( id == "choicesTransactionsPerSecond"){
        choiceContainer = $("#choicesTransactionsPerSecond");
        refreshTransactionsPerSecond(false);
    } else if ( id == "choicesTotalTPS"){
        choiceContainer = $("#choicesTotalTPS");
        refreshTotalTPS(false);
    } else if ( id == "choicesResponseTimeVsRequest"){
        choiceContainer = $("#choicesResponseTimeVsRequest");
        refreshResponseTimeVsRequest();
    } else if ( id == "choicesLatencyVsRequest"){
        choiceContainer = $("#choicesLatencyVsRequest");
        refreshLatenciesVsRequest();
    }
    var color = checked ? "black" : "#818181";
    if(choiceContainer != null) {
        choiceContainer.find("label").each(function(){
            this.style.color = color;
        });
    }
}

