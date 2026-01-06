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
        data: {"result": {"minY": 18.0, "minX": 0.0, "maxY": 11318.0, "series": [{"data": [[0.0, 18.0], [0.1, 25.0], [0.2, 27.0], [0.3, 30.0], [0.4, 32.0], [0.5, 33.0], [0.6, 34.0], [0.7, 34.0], [0.8, 35.0], [0.9, 36.0], [1.0, 36.0], [1.1, 36.0], [1.2, 37.0], [1.3, 37.0], [1.4, 37.0], [1.5, 38.0], [1.6, 38.0], [1.7, 38.0], [1.8, 38.0], [1.9, 38.0], [2.0, 39.0], [2.1, 39.0], [2.2, 39.0], [2.3, 39.0], [2.4, 39.0], [2.5, 40.0], [2.6, 40.0], [2.7, 40.0], [2.8, 40.0], [2.9, 40.0], [3.0, 40.0], [3.1, 41.0], [3.2, 41.0], [3.3, 41.0], [3.4, 41.0], [3.5, 41.0], [3.6, 41.0], [3.7, 41.0], [3.8, 41.0], [3.9, 42.0], [4.0, 42.0], [4.1, 42.0], [4.2, 42.0], [4.3, 42.0], [4.4, 42.0], [4.5, 42.0], [4.6, 42.0], [4.7, 42.0], [4.8, 42.0], [4.9, 43.0], [5.0, 43.0], [5.1, 43.0], [5.2, 43.0], [5.3, 43.0], [5.4, 43.0], [5.5, 43.0], [5.6, 43.0], [5.7, 43.0], [5.8, 43.0], [5.9, 44.0], [6.0, 44.0], [6.1, 44.0], [6.2, 44.0], [6.3, 44.0], [6.4, 44.0], [6.5, 44.0], [6.6, 44.0], [6.7, 44.0], [6.8, 44.0], [6.9, 44.0], [7.0, 44.0], [7.1, 44.0], [7.2, 45.0], [7.3, 45.0], [7.4, 45.0], [7.5, 45.0], [7.6, 45.0], [7.7, 45.0], [7.8, 45.0], [7.9, 45.0], [8.0, 45.0], [8.1, 45.0], [8.2, 45.0], [8.3, 45.0], [8.4, 45.0], [8.5, 45.0], [8.6, 45.0], [8.7, 46.0], [8.8, 46.0], [8.9, 46.0], [9.0, 46.0], [9.1, 46.0], [9.2, 46.0], [9.3, 46.0], [9.4, 46.0], [9.5, 46.0], [9.6, 46.0], [9.7, 46.0], [9.8, 46.0], [9.9, 46.0], [10.0, 46.0], [10.1, 46.0], [10.2, 46.0], [10.3, 47.0], [10.4, 47.0], [10.5, 47.0], [10.6, 47.0], [10.7, 47.0], [10.8, 47.0], [10.9, 47.0], [11.0, 47.0], [11.1, 47.0], [11.2, 47.0], [11.3, 47.0], [11.4, 47.0], [11.5, 47.0], [11.6, 47.0], [11.7, 47.0], [11.8, 47.0], [11.9, 47.0], [12.0, 48.0], [12.1, 48.0], [12.2, 48.0], [12.3, 48.0], [12.4, 48.0], [12.5, 48.0], [12.6, 48.0], [12.7, 48.0], [12.8, 48.0], [12.9, 48.0], [13.0, 48.0], [13.1, 48.0], [13.2, 48.0], [13.3, 48.0], [13.4, 48.0], [13.5, 48.0], [13.6, 48.0], [13.7, 49.0], [13.8, 49.0], [13.9, 49.0], [14.0, 49.0], [14.1, 49.0], [14.2, 49.0], [14.3, 49.0], [14.4, 49.0], [14.5, 49.0], [14.6, 49.0], [14.7, 49.0], [14.8, 49.0], [14.9, 49.0], [15.0, 49.0], [15.1, 49.0], [15.2, 49.0], [15.3, 49.0], [15.4, 49.0], [15.5, 50.0], [15.6, 50.0], [15.7, 50.0], [15.8, 50.0], [15.9, 50.0], [16.0, 50.0], [16.1, 50.0], [16.2, 50.0], [16.3, 50.0], [16.4, 50.0], [16.5, 50.0], [16.6, 50.0], [16.7, 50.0], [16.8, 50.0], [16.9, 50.0], [17.0, 50.0], [17.1, 50.0], [17.2, 50.0], [17.3, 50.0], [17.4, 50.0], [17.5, 51.0], [17.6, 51.0], [17.7, 51.0], [17.8, 51.0], [17.9, 51.0], [18.0, 51.0], [18.1, 51.0], [18.2, 51.0], [18.3, 51.0], [18.4, 51.0], [18.5, 51.0], [18.6, 51.0], [18.7, 51.0], [18.8, 51.0], [18.9, 51.0], [19.0, 51.0], [19.1, 51.0], [19.2, 51.0], [19.3, 51.0], [19.4, 51.0], [19.5, 52.0], [19.6, 52.0], [19.7, 52.0], [19.8, 52.0], [19.9, 52.0], [20.0, 52.0], [20.1, 52.0], [20.2, 52.0], [20.3, 52.0], [20.4, 52.0], [20.5, 52.0], [20.6, 52.0], [20.7, 52.0], [20.8, 52.0], [20.9, 52.0], [21.0, 52.0], [21.1, 52.0], [21.2, 52.0], [21.3, 52.0], [21.4, 52.0], [21.5, 52.0], [21.6, 53.0], [21.7, 53.0], [21.8, 53.0], [21.9, 53.0], [22.0, 53.0], [22.1, 53.0], [22.2, 53.0], [22.3, 53.0], [22.4, 53.0], [22.5, 53.0], [22.6, 53.0], [22.7, 53.0], [22.8, 53.0], [22.9, 53.0], [23.0, 53.0], [23.1, 53.0], [23.2, 53.0], [23.3, 53.0], [23.4, 53.0], [23.5, 53.0], [23.6, 53.0], [23.7, 54.0], [23.8, 54.0], [23.9, 54.0], [24.0, 54.0], [24.1, 54.0], [24.2, 54.0], [24.3, 54.0], [24.4, 54.0], [24.5, 54.0], [24.6, 54.0], [24.7, 54.0], [24.8, 54.0], [24.9, 54.0], [25.0, 54.0], [25.1, 54.0], [25.2, 54.0], [25.3, 54.0], [25.4, 54.0], [25.5, 54.0], [25.6, 54.0], [25.7, 54.0], [25.8, 54.0], [25.9, 55.0], [26.0, 55.0], [26.1, 55.0], [26.2, 55.0], [26.3, 55.0], [26.4, 55.0], [26.5, 55.0], [26.6, 55.0], [26.7, 55.0], [26.8, 55.0], [26.9, 55.0], [27.0, 55.0], [27.1, 55.0], [27.2, 55.0], [27.3, 55.0], [27.4, 55.0], [27.5, 55.0], [27.6, 55.0], [27.7, 55.0], [27.8, 55.0], [27.9, 55.0], [28.0, 56.0], [28.1, 56.0], [28.2, 56.0], [28.3, 56.0], [28.4, 56.0], [28.5, 56.0], [28.6, 56.0], [28.7, 56.0], [28.8, 56.0], [28.9, 56.0], [29.0, 56.0], [29.1, 56.0], [29.2, 56.0], [29.3, 56.0], [29.4, 56.0], [29.5, 56.0], [29.6, 56.0], [29.7, 56.0], [29.8, 56.0], [29.9, 56.0], [30.0, 56.0], [30.1, 57.0], [30.2, 57.0], [30.3, 57.0], [30.4, 57.0], [30.5, 57.0], [30.6, 57.0], [30.7, 57.0], [30.8, 57.0], [30.9, 57.0], [31.0, 57.0], [31.1, 57.0], [31.2, 57.0], [31.3, 57.0], [31.4, 57.0], [31.5, 57.0], [31.6, 57.0], [31.7, 57.0], [31.8, 57.0], [31.9, 57.0], [32.0, 57.0], [32.1, 57.0], [32.2, 58.0], [32.3, 58.0], [32.4, 58.0], [32.5, 58.0], [32.6, 58.0], [32.7, 58.0], [32.8, 58.0], [32.9, 58.0], [33.0, 58.0], [33.1, 58.0], [33.2, 58.0], [33.3, 58.0], [33.4, 58.0], [33.5, 58.0], [33.6, 58.0], [33.7, 58.0], [33.8, 58.0], [33.9, 58.0], [34.0, 58.0], [34.1, 58.0], [34.2, 58.0], [34.3, 59.0], [34.4, 59.0], [34.5, 59.0], [34.6, 59.0], [34.7, 59.0], [34.8, 59.0], [34.9, 59.0], [35.0, 59.0], [35.1, 59.0], [35.2, 59.0], [35.3, 59.0], [35.4, 59.0], [35.5, 59.0], [35.6, 59.0], [35.7, 59.0], [35.8, 59.0], [35.9, 59.0], [36.0, 59.0], [36.1, 59.0], [36.2, 60.0], [36.3, 60.0], [36.4, 60.0], [36.5, 60.0], [36.6, 60.0], [36.7, 60.0], [36.8, 60.0], [36.9, 60.0], [37.0, 60.0], [37.1, 60.0], [37.2, 60.0], [37.3, 60.0], [37.4, 60.0], [37.5, 60.0], [37.6, 60.0], [37.7, 60.0], [37.8, 60.0], [37.9, 60.0], [38.0, 60.0], [38.1, 60.0], [38.2, 61.0], [38.3, 61.0], [38.4, 61.0], [38.5, 61.0], [38.6, 61.0], [38.7, 61.0], [38.8, 61.0], [38.9, 61.0], [39.0, 61.0], [39.1, 61.0], [39.2, 61.0], [39.3, 61.0], [39.4, 61.0], [39.5, 61.0], [39.6, 61.0], [39.7, 61.0], [39.8, 61.0], [39.9, 61.0], [40.0, 61.0], [40.1, 62.0], [40.2, 62.0], [40.3, 62.0], [40.4, 62.0], [40.5, 62.0], [40.6, 62.0], [40.7, 62.0], [40.8, 62.0], [40.9, 62.0], [41.0, 62.0], [41.1, 62.0], [41.2, 62.0], [41.3, 62.0], [41.4, 62.0], [41.5, 62.0], [41.6, 62.0], [41.7, 62.0], [41.8, 62.0], [41.9, 62.0], [42.0, 63.0], [42.1, 63.0], [42.2, 63.0], [42.3, 63.0], [42.4, 63.0], [42.5, 63.0], [42.6, 63.0], [42.7, 63.0], [42.8, 63.0], [42.9, 63.0], [43.0, 63.0], [43.1, 63.0], [43.2, 63.0], [43.3, 63.0], [43.4, 63.0], [43.5, 63.0], [43.6, 63.0], [43.7, 63.0], [43.8, 63.0], [43.9, 64.0], [44.0, 64.0], [44.1, 64.0], [44.2, 64.0], [44.3, 64.0], [44.4, 64.0], [44.5, 64.0], [44.6, 64.0], [44.7, 64.0], [44.8, 64.0], [44.9, 64.0], [45.0, 64.0], [45.1, 64.0], [45.2, 64.0], [45.3, 64.0], [45.4, 64.0], [45.5, 64.0], [45.6, 64.0], [45.7, 65.0], [45.8, 65.0], [45.9, 65.0], [46.0, 65.0], [46.1, 65.0], [46.2, 65.0], [46.3, 65.0], [46.4, 65.0], [46.5, 65.0], [46.6, 65.0], [46.7, 65.0], [46.8, 65.0], [46.9, 65.0], [47.0, 65.0], [47.1, 65.0], [47.2, 65.0], [47.3, 66.0], [47.4, 66.0], [47.5, 66.0], [47.6, 66.0], [47.7, 66.0], [47.8, 66.0], [47.9, 66.0], [48.0, 66.0], [48.1, 66.0], [48.2, 66.0], [48.3, 66.0], [48.4, 66.0], [48.5, 66.0], [48.6, 66.0], [48.7, 66.0], [48.8, 66.0], [48.9, 67.0], [49.0, 67.0], [49.1, 67.0], [49.2, 67.0], [49.3, 67.0], [49.4, 67.0], [49.5, 67.0], [49.6, 67.0], [49.7, 67.0], [49.8, 67.0], [49.9, 67.0], [50.0, 67.0], [50.1, 67.0], [50.2, 67.0], [50.3, 67.0], [50.4, 67.0], [50.5, 68.0], [50.6, 68.0], [50.7, 68.0], [50.8, 68.0], [50.9, 68.0], [51.0, 68.0], [51.1, 68.0], [51.2, 68.0], [51.3, 68.0], [51.4, 68.0], [51.5, 68.0], [51.6, 68.0], [51.7, 68.0], [51.8, 68.0], [51.9, 69.0], [52.0, 69.0], [52.1, 69.0], [52.2, 69.0], [52.3, 69.0], [52.4, 69.0], [52.5, 69.0], [52.6, 69.0], [52.7, 69.0], [52.8, 69.0], [52.9, 69.0], [53.0, 69.0], [53.1, 69.0], [53.2, 69.0], [53.3, 70.0], [53.4, 70.0], [53.5, 70.0], [53.6, 70.0], [53.7, 70.0], [53.8, 70.0], [53.9, 70.0], [54.0, 70.0], [54.1, 70.0], [54.2, 70.0], [54.3, 70.0], [54.4, 70.0], [54.5, 70.0], [54.6, 71.0], [54.7, 71.0], [54.8, 71.0], [54.9, 71.0], [55.0, 71.0], [55.1, 71.0], [55.2, 71.0], [55.3, 71.0], [55.4, 71.0], [55.5, 71.0], [55.6, 71.0], [55.7, 71.0], [55.8, 72.0], [55.9, 72.0], [56.0, 72.0], [56.1, 72.0], [56.2, 72.0], [56.3, 72.0], [56.4, 72.0], [56.5, 72.0], [56.6, 72.0], [56.7, 72.0], [56.8, 72.0], [56.9, 72.0], [57.0, 73.0], [57.1, 73.0], [57.2, 73.0], [57.3, 73.0], [57.4, 73.0], [57.5, 73.0], [57.6, 73.0], [57.7, 73.0], [57.8, 73.0], [57.9, 73.0], [58.0, 73.0], [58.1, 73.0], [58.2, 74.0], [58.3, 74.0], [58.4, 74.0], [58.5, 74.0], [58.6, 74.0], [58.7, 74.0], [58.8, 74.0], [58.9, 74.0], [59.0, 74.0], [59.1, 74.0], [59.2, 74.0], [59.3, 75.0], [59.4, 75.0], [59.5, 75.0], [59.6, 75.0], [59.7, 75.0], [59.8, 75.0], [59.9, 75.0], [60.0, 75.0], [60.1, 75.0], [60.2, 76.0], [60.3, 76.0], [60.4, 76.0], [60.5, 76.0], [60.6, 76.0], [60.7, 76.0], [60.8, 76.0], [60.9, 76.0], [61.0, 76.0], [61.1, 76.0], [61.2, 77.0], [61.3, 77.0], [61.4, 77.0], [61.5, 77.0], [61.6, 77.0], [61.7, 77.0], [61.8, 77.0], [61.9, 77.0], [62.0, 78.0], [62.1, 78.0], [62.2, 78.0], [62.3, 78.0], [62.4, 78.0], [62.5, 78.0], [62.6, 78.0], [62.7, 78.0], [62.8, 78.0], [62.9, 79.0], [63.0, 79.0], [63.1, 79.0], [63.2, 79.0], [63.3, 79.0], [63.4, 79.0], [63.5, 79.0], [63.6, 79.0], [63.7, 80.0], [63.8, 80.0], [63.9, 80.0], [64.0, 80.0], [64.1, 80.0], [64.2, 80.0], [64.3, 80.0], [64.4, 81.0], [64.5, 81.0], [64.6, 81.0], [64.7, 81.0], [64.8, 81.0], [64.9, 81.0], [65.0, 81.0], [65.1, 82.0], [65.2, 82.0], [65.3, 82.0], [65.4, 82.0], [65.5, 82.0], [65.6, 82.0], [65.7, 82.0], [65.8, 83.0], [65.9, 83.0], [66.0, 83.0], [66.1, 83.0], [66.2, 83.0], [66.3, 83.0], [66.4, 83.0], [66.5, 84.0], [66.6, 84.0], [66.7, 84.0], [66.8, 84.0], [66.9, 84.0], [67.0, 84.0], [67.1, 85.0], [67.2, 85.0], [67.3, 85.0], [67.4, 85.0], [67.5, 85.0], [67.6, 85.0], [67.7, 86.0], [67.8, 86.0], [67.9, 86.0], [68.0, 86.0], [68.1, 86.0], [68.2, 87.0], [68.3, 87.0], [68.4, 87.0], [68.5, 87.0], [68.6, 87.0], [68.7, 88.0], [68.8, 88.0], [68.9, 88.0], [69.0, 88.0], [69.1, 88.0], [69.2, 89.0], [69.3, 89.0], [69.4, 89.0], [69.5, 89.0], [69.6, 89.0], [69.7, 90.0], [69.8, 90.0], [69.9, 90.0], [70.0, 90.0], [70.1, 91.0], [70.2, 91.0], [70.3, 91.0], [70.4, 91.0], [70.5, 92.0], [70.6, 92.0], [70.7, 92.0], [70.8, 92.0], [70.9, 93.0], [71.0, 93.0], [71.1, 93.0], [71.2, 93.0], [71.3, 94.0], [71.4, 94.0], [71.5, 94.0], [71.6, 95.0], [71.7, 95.0], [71.8, 95.0], [71.9, 95.0], [72.0, 96.0], [72.1, 96.0], [72.2, 96.0], [72.3, 97.0], [72.4, 97.0], [72.5, 97.0], [72.6, 98.0], [72.7, 98.0], [72.8, 99.0], [72.9, 99.0], [73.0, 99.0], [73.1, 100.0], [73.2, 100.0], [73.3, 100.0], [73.4, 101.0], [73.5, 101.0], [73.6, 102.0], [73.7, 102.0], [73.8, 103.0], [73.9, 103.0], [74.0, 104.0], [74.1, 104.0], [74.2, 104.0], [74.3, 105.0], [74.4, 105.0], [74.5, 106.0], [74.6, 106.0], [74.7, 107.0], [74.8, 107.0], [74.9, 108.0], [75.0, 109.0], [75.1, 109.0], [75.2, 110.0], [75.3, 110.0], [75.4, 111.0], [75.5, 112.0], [75.6, 112.0], [75.7, 113.0], [75.8, 114.0], [75.9, 114.0], [76.0, 115.0], [76.1, 116.0], [76.2, 117.0], [76.3, 118.0], [76.4, 119.0], [76.5, 120.0], [76.6, 120.0], [76.7, 122.0], [76.8, 123.0], [76.9, 124.0], [77.0, 125.0], [77.1, 126.0], [77.2, 127.0], [77.3, 128.0], [77.4, 129.0], [77.5, 131.0], [77.6, 132.0], [77.7, 133.0], [77.8, 134.0], [77.9, 136.0], [78.0, 137.0], [78.1, 139.0], [78.2, 140.0], [78.3, 142.0], [78.4, 143.0], [78.5, 145.0], [78.6, 146.0], [78.7, 148.0], [78.8, 150.0], [78.9, 151.0], [79.0, 153.0], [79.1, 155.0], [79.2, 156.0], [79.3, 158.0], [79.4, 160.0], [79.5, 162.0], [79.6, 164.0], [79.7, 165.0], [79.8, 167.0], [79.9, 170.0], [80.0, 172.0], [80.1, 174.0], [80.2, 176.0], [80.3, 178.0], [80.4, 180.0], [80.5, 183.0], [80.6, 185.0], [80.7, 187.0], [80.8, 189.0], [80.9, 190.0], [81.0, 192.0], [81.1, 194.0], [81.2, 196.0], [81.3, 198.0], [81.4, 199.0], [81.5, 201.0], [81.6, 203.0], [81.7, 205.0], [81.8, 206.0], [81.9, 208.0], [82.0, 211.0], [82.1, 213.0], [82.2, 215.0], [82.3, 217.0], [82.4, 219.0], [82.5, 222.0], [82.6, 224.0], [82.7, 226.0], [82.8, 228.0], [82.9, 231.0], [83.0, 233.0], [83.1, 235.0], [83.2, 237.0], [83.3, 239.0], [83.4, 241.0], [83.5, 243.0], [83.6, 245.0], [83.7, 247.0], [83.8, 249.0], [83.9, 251.0], [84.0, 253.0], [84.1, 255.0], [84.2, 257.0], [84.3, 259.0], [84.4, 261.0], [84.5, 263.0], [84.6, 265.0], [84.7, 267.0], [84.8, 270.0], [84.9, 272.0], [85.0, 274.0], [85.1, 277.0], [85.2, 279.0], [85.3, 281.0], [85.4, 284.0], [85.5, 286.0], [85.6, 289.0], [85.7, 290.0], [85.8, 292.0], [85.9, 294.0], [86.0, 296.0], [86.1, 299.0], [86.2, 301.0], [86.3, 303.0], [86.4, 305.0], [86.5, 308.0], [86.6, 310.0], [86.7, 313.0], [86.8, 315.0], [86.9, 318.0], [87.0, 321.0], [87.1, 324.0], [87.2, 326.0], [87.3, 329.0], [87.4, 332.0], [87.5, 334.0], [87.6, 337.0], [87.7, 339.0], [87.8, 341.0], [87.9, 344.0], [88.0, 346.0], [88.1, 348.0], [88.2, 351.0], [88.3, 353.0], [88.4, 356.0], [88.5, 358.0], [88.6, 361.0], [88.7, 364.0], [88.8, 366.0], [88.9, 369.0], [89.0, 372.0], [89.1, 375.0], [89.2, 377.0], [89.3, 380.0], [89.4, 383.0], [89.5, 386.0], [89.6, 389.0], [89.7, 392.0], [89.8, 394.0], [89.9, 397.0], [90.0, 400.0], [90.1, 402.0], [90.2, 404.0], [90.3, 407.0], [90.4, 410.0], [90.5, 413.0], [90.6, 416.0], [90.7, 420.0], [90.8, 423.0], [90.9, 426.0], [91.0, 429.0], [91.1, 432.0], [91.2, 435.0], [91.3, 438.0], [91.4, 441.0], [91.5, 445.0], [91.6, 448.0], [91.7, 451.0], [91.8, 454.0], [91.9, 457.0], [92.0, 460.0], [92.1, 463.0], [92.2, 466.0], [92.3, 470.0], [92.4, 473.0], [92.5, 477.0], [92.6, 481.0], [92.7, 485.0], [92.8, 488.0], [92.9, 492.0], [93.0, 495.0], [93.1, 499.0], [93.2, 502.0], [93.3, 505.0], [93.4, 508.0], [93.5, 511.0], [93.6, 515.0], [93.7, 519.0], [93.8, 524.0], [93.9, 528.0], [94.0, 533.0], [94.1, 537.0], [94.2, 541.0], [94.3, 545.0], [94.4, 549.0], [94.5, 554.0], [94.6, 558.0], [94.7, 563.0], [94.8, 567.0], [94.9, 572.0], [95.0, 578.0], [95.1, 583.0], [95.2, 587.0], [95.3, 592.0], [95.4, 597.0], [95.5, 602.0], [95.6, 607.0], [95.7, 612.0], [95.8, 618.0], [95.9, 624.0], [96.0, 630.0], [96.1, 637.0], [96.2, 644.0], [96.3, 650.0], [96.4, 657.0], [96.5, 664.0], [96.6, 671.0], [96.7, 679.0], [96.8, 688.0], [96.9, 696.0], [97.0, 705.0], [97.1, 714.0], [97.2, 724.0], [97.3, 736.0], [97.4, 749.0], [97.5, 760.0], [97.6, 773.0], [97.7, 785.0], [97.8, 799.0], [97.9, 811.0], [98.0, 826.0], [98.1, 844.0], [98.2, 862.0], [98.3, 882.0], [98.4, 900.0], [98.5, 921.0], [98.6, 947.0], [98.7, 979.0], [98.8, 1011.0], [98.9, 1050.0], [99.0, 1093.0], [99.1, 1140.0], [99.2, 1195.0], [99.3, 1278.0], [99.4, 1381.0], [99.5, 1486.0], [99.6, 1658.0], [99.7, 1996.0], [99.8, 3420.0], [99.9, 5983.0]], "isOverall": false, "label": "get_network", "isController": false}], "supportsControllersDiscrimination": true, "maxX": 100.0, "title": "Response Time Percentiles"}},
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
        data: {"result": {"minY": 1.0, "minX": 0.0, "maxY": 148486.0, "series": [{"data": [[0.0, 148486.0], [600.0, 3039.0], [700.0, 1758.0], [800.0, 1200.0], [900.0, 749.0], [1000.0, 496.0], [1100.0, 394.0], [1200.0, 245.0], [1300.0, 196.0], [1400.0, 175.0], [1500.0, 114.0], [1600.0, 118.0], [1700.0, 58.0], [1800.0, 63.0], [1900.0, 39.0], [2000.0, 37.0], [2100.0, 36.0], [2300.0, 32.0], [2200.0, 16.0], [2400.0, 12.0], [2500.0, 13.0], [2600.0, 5.0], [2700.0, 8.0], [2800.0, 13.0], [2900.0, 10.0], [3000.0, 6.0], [3100.0, 4.0], [3200.0, 4.0], [3300.0, 2.0], [3400.0, 5.0], [3500.0, 8.0], [3600.0, 7.0], [3700.0, 7.0], [3800.0, 4.0], [3900.0, 5.0], [4000.0, 3.0], [4200.0, 7.0], [4100.0, 5.0], [4300.0, 1.0], [4500.0, 2.0], [4400.0, 1.0], [4800.0, 1.0], [4700.0, 1.0], [5100.0, 3.0], [4900.0, 2.0], [5000.0, 1.0], [5300.0, 22.0], [5200.0, 14.0], [5400.0, 30.0], [5500.0, 20.0], [5600.0, 4.0], [5700.0, 6.0], [5800.0, 9.0], [6000.0, 94.0], [5900.0, 49.0], [6100.0, 11.0], [6800.0, 1.0], [7000.0, 1.0], [7400.0, 2.0], [7600.0, 2.0], [7700.0, 3.0], [7800.0, 2.0], [7900.0, 3.0], [8000.0, 2.0], [8100.0, 1.0], [8200.0, 2.0], [8500.0, 2.0], [8700.0, 1.0], [8600.0, 3.0], [8900.0, 5.0], [9000.0, 4.0], [9100.0, 4.0], [9200.0, 3.0], [8800.0, 4.0], [9300.0, 4.0], [9400.0, 4.0], [9500.0, 4.0], [9700.0, 4.0], [9600.0, 1.0], [9800.0, 3.0], [9900.0, 6.0], [10000.0, 4.0], [10100.0, 2.0], [10200.0, 1.0], [10300.0, 4.0], [10400.0, 1.0], [10500.0, 1.0], [11300.0, 1.0], [100.0, 16938.0], [200.0, 9620.0], [300.0, 7835.0], [400.0, 6368.0], [500.0, 4715.0]], "isOverall": false, "label": "get_network", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 100, "maxX": 11300.0, "title": "Response Time Distribution"}},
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
        data: {"result": {"minY": 993.0, "minX": 0.0, "ticks": [[0, "Requests having \nresponse time <= 500ms"], [1, "Requests having \nresponse time > 500ms and <= 1,500ms"], [2, "Requests having \nresponse time > 1,500ms"], [3, "Requests in error"]], "maxY": 187247.0, "series": [{"data": [[0.0, 187247.0]], "color": "#9ACD32", "isOverall": false, "label": "Requests having \nresponse time <= 500ms", "isController": false}, {"data": [[1.0, 12884.0]], "color": "yellow", "isOverall": false, "label": "Requests having \nresponse time > 500ms and <= 1,500ms", "isController": false}, {"data": [[2.0, 993.0]], "color": "orange", "isOverall": false, "label": "Requests having \nresponse time > 1,500ms", "isController": false}, {"data": [[3.0, 2087.0]], "color": "#FF6347", "isOverall": false, "label": "Requests in error", "isController": false}], "supportsControllersDiscrimination": false, "maxX": 3.0, "title": "Synthetic Response Times Distribution"}},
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
        data: {"result": {"minY": 48.36081184683051, "minX": 1.7675775E12, "maxY": 305.33765858451676, "series": [{"data": [[1.7675778E12, 49.92332327400381], [1.7675775E12, 48.36081184683051], [1.76757762E12, 305.33765858451676], [1.76757756E12, 50.0], [1.76757774E12, 50.0], [1.76757768E12, 136.34272982660013]], "isOverall": false, "label": "성능테스트", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.7675778E12, "title": "Active Threads Over Time"}},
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
        data: {"result": {"minY": 31.0, "minX": 1.0, "maxY": 2554.0, "series": [{"data": [[2.0, 1260.0], [3.0, 702.6666666666667], [4.0, 1029.5], [5.0, 313.0], [6.0, 506.33333333333337], [7.0, 99.0], [8.0, 1481.0], [9.0, 714.6666666666666], [10.0, 330.0], [11.0, 1035.6666666666667], [12.0, 118.0], [13.0, 749.6], [14.0, 31.0], [15.0, 797.6666666666666], [16.0, 470.5], [17.0, 846.9230769230768], [18.0, 1462.0], [19.0, 100.49152542372883], [20.0, 127.75555555555565], [21.0, 67.58163265306123], [22.0, 71.73255813953489], [23.0, 85.24489795918366], [24.0, 83.80555555555553], [25.0, 80.96330275229357], [26.0, 61.739837398373986], [27.0, 64.41739130434783], [28.0, 62.02941176470586], [29.0, 91.78857142857142], [30.0, 69.34736842105262], [31.0, 61.39864864864868], [32.0, 86.53529411764707], [33.0, 62.98076923076925], [34.0, 64.54330708661413], [35.0, 63.012578616352194], [36.0, 83.01398601398597], [37.0, 105.2146892655367], [38.0, 75.57627118644069], [39.0, 73.05649717514123], [40.0, 74.85561497326202], [41.0, 70.12121212121208], [42.0, 69.28823529411768], [43.0, 96.03056768558949], [44.0, 73.31382978723406], [45.0, 109.63157894736844], [46.0, 81.07142857142857], [47.0, 82.175], [48.0, 89.7843866171004], [49.0, 81.4511278195489], [50.0, 71.62567117406965], [53.0, 1360.3333333333333], [54.0, 854.0], [59.0, 1130.8], [63.0, 1477.25], [67.0, 1903.5], [66.0, 1690.0], [71.0, 1417.0], [70.0, 1353.0], [69.0, 2341.0], [68.0, 1334.0], [74.0, 2039.0], [72.0, 1776.0], [77.0, 1329.0], [83.0, 1149.0], [82.0, 2491.0], [81.0, 1766.4], [87.0, 1705.0], [84.0, 2087.0], [95.0, 1798.3333333333333], [94.0, 2421.0], [93.0, 1689.0], [92.0, 1707.0], [99.0, 1652.0], [98.0, 1414.5], [97.0, 1428.0], [103.0, 2098.5], [101.0, 1653.0], [100.0, 1418.0], [106.0, 1478.0], [111.0, 1938.0], [109.0, 1935.75], [108.0, 1558.0], [115.0, 1795.0], [114.0, 1624.3333333333333], [118.0, 899.0], [117.0, 2166.0], [116.0, 2223.0], [123.0, 1497.0], [122.0, 1558.0], [121.0, 1729.6666666666667], [127.0, 1977.0], [126.0, 2352.0], [125.0, 2086.5], [135.0, 2007.0], [134.0, 2099.0], [133.0, 1813.0], [131.0, 1685.0], [130.0, 1838.0], [128.0, 2163.0], [142.0, 2183.0], [141.0, 2554.0], [140.0, 1560.0], [139.0, 1935.0], [138.0, 1544.0], [137.0, 2353.0], [136.0, 1773.0], [151.0, 2294.0], [150.0, 2180.5], [148.0, 1517.0], [147.0, 1821.0], [146.0, 1698.6666666666667], [144.0, 1605.0], [156.0, 1791.4], [167.0, 2266.0], [166.0, 2274.0], [165.0, 1725.0], [163.0, 2326.0], [161.0, 1987.0], [160.0, 2304.5], [175.0, 2227.0], [174.0, 2314.0], [172.0, 1671.0], [171.0, 1369.0], [170.0, 2053.5], [168.0, 2472.0], [183.0, 106.0], [182.0, 116.0], [181.0, 118.0], [180.0, 110.0], [179.0, 129.0], [177.0, 2164.0], [190.0, 239.0], [189.0, 105.0], [188.0, 187.0], [187.0, 238.0], [186.0, 272.5], [184.0, 106.0], [198.0, 225.0], [197.0, 186.33333333333334], [195.0, 174.0], [194.0, 180.0], [192.0, 139.5], [205.0, 191.0], [203.0, 188.0], [202.0, 1641.0], [201.0, 195.0], [200.0, 179.0], [214.0, 2119.0], [212.0, 1599.0], [211.0, 205.5], [210.0, 135.0], [208.0, 150.33333333333334], [222.0, 888.0], [217.0, 145.0], [216.0, 928.6], [231.0, 229.5], [230.0, 198.66666666666666], [225.0, 434.59999999999997], [237.0, 249.00000000000003], [232.0, 184.0], [246.0, 181.0], [243.0, 237.0], [255.0, 343.0], [254.0, 247.0], [253.0, 293.0], [252.0, 257.0], [251.0, 270.0], [250.0, 241.75], [269.0, 811.6666666666666], [271.0, 183.0], [268.0, 648.0], [267.0, 242.0], [266.0, 169.66666666666666], [265.0, 187.5], [260.0, 232.0], [259.0, 255.0], [258.0, 271.0], [256.0, 2075.0], [287.0, 177.33333333333334], [285.0, 1013.5], [283.0, 676.0], [281.0, 194.5], [280.0, 612.0], [279.0, 174.5], [278.0, 207.25], [277.0, 226.0], [275.0, 196.33333333333334], [274.0, 205.8], [291.0, 148.0], [301.0, 173.33333333333334], [303.0, 106.0], [300.0, 181.0], [299.0, 285.0], [298.0, 225.33333333333331], [295.0, 197.33333333333334], [294.0, 261.0], [292.0, 216.0], [290.0, 186.83333333333334], [289.0, 177.33333333333334], [307.0, 160.0], [316.0, 187.33333333333334], [314.0, 151.2], [313.0, 172.66666666666666], [311.0, 261.5], [310.0, 228.16666666666669], [306.0, 727.3333333333333], [305.0, 137.0], [304.0, 212.46153846153845], [323.0, 224.5], [334.0, 300.0], [333.0, 283.74999999999994], [331.0, 327.4], [328.0, 223.55555555555554], [327.0, 239.25], [326.0, 167.75], [325.0, 197.36363636363637], [322.0, 179.0], [321.0, 231.0], [320.0, 190.16666666666669], [349.0, 200.10000000000002], [350.0, 497.2890170596944], [348.0, 246.99999999999997], [339.0, 208.33333333333334], [338.0, 182.0], [337.0, 242.0], [336.0, 210.75], [347.0, 136.0], [346.0, 240.54999999999998], [345.0, 243.55555555555557], [343.0, 147.5], [342.0, 261.75], [341.0, 227.14285714285714], [340.0, 287.3333333333333], [1.0, 541.0]], "isOverall": false, "label": "get_network", "isController": false}, {"data": [[110.81779529651762, 159.67700075291668]], "isOverall": false, "label": "get_network-Aggregated", "isController": false}], "supportsControllersDiscrimination": true, "maxX": 350.0, "title": "Time VS Threads"}},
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
        data : {"result": {"minY": 114447.85, "minX": 1.7675775E12, "maxY": 1397922.8666666667, "series": [{"data": [[1.7675778E12, 478670.65], [1.7675775E12, 730659.6333333333], [1.76757762E12, 1059686.55], [1.76757756E12, 1145007.95], [1.76757774E12, 1397922.8666666667], [1.76757768E12, 1352454.9166666667]], "isOverall": false, "label": "Bytes received per second", "isController": false}, {"data": [[1.7675778E12, 114447.85], [1.7675775E12, 174684.93333333332], [1.76757762E12, 243899.51666666666], [1.76757756E12, 273834.73333333334], [1.76757774E12, 334425.3], [1.76757768E12, 291047.2166666667]], "isOverall": false, "label": "Bytes sent per second", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.7675778E12, "title": "Bytes Throughput Over Time"}},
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
        data: {"result": {"minY": 63.09669940563963, "minX": 1.7675775E12, "maxY": 467.39201803311784, "series": [{"data": [[1.7675778E12, 64.34649257867818], [1.7675775E12, 97.1890812250335], [1.76757762E12, 467.39201803311784], [1.76757756E12, 77.02944658944587], [1.76757774E12, 63.09669940563963], [1.76757768E12, 165.53438922793742]], "isOverall": false, "label": "get_network", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.7675778E12, "title": "Response Time Over Time"}},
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
        data: {"result": {"minY": 63.092315474433775, "minX": 1.7675775E12, "maxY": 466.8277605987935, "series": [{"data": [[1.7675778E12, 64.34359795528746], [1.7675775E12, 97.15171690271482], [1.76757762E12, 466.8277605987935], [1.76757756E12, 77.02424710424731], [1.76757774E12, 63.092315474433775], [1.76757768E12, 165.51891407536385]], "isOverall": false, "label": "get_network", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.7675778E12, "title": "Latencies Over Time"}},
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
        data: {"result": {"minY": 0.0, "minX": 1.7675775E12, "maxY": 53.02681848394668, "series": [{"data": [[1.7675778E12, 0.0], [1.7675775E12, 1.2543679134890802], [1.76757762E12, 53.02681848394668], [1.76757756E12, 0.045379665379666034], [1.76757774E12, 0.04116258483328403], [1.76757768E12, 0.35779327714811804]], "isOverall": false, "label": "get_network", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.7675778E12, "title": "Connect Time Over Time"}},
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
        data: {"result": {"minY": 27.0, "minX": 1.7675775E12, "maxY": 11318.0, "series": [{"data": [[1.7675778E12, 558.0], [1.7675775E12, 3047.0], [1.76757762E12, 11318.0], [1.76757756E12, 1420.0], [1.76757774E12, 517.0], [1.76757768E12, 2606.0]], "isOverall": false, "label": "Max", "isController": false}, {"data": [[1.7675778E12, 29.0], [1.7675775E12, 28.0], [1.76757762E12, 28.0], [1.76757756E12, 27.0], [1.76757774E12, 28.0], [1.76757768E12, 30.0]], "isOverall": false, "label": "Min", "isController": false}, {"data": [[1.7675778E12, 82.0], [1.7675775E12, 139.0], [1.76757762E12, 770.0], [1.76757756E12, 103.0], [1.76757774E12, 79.0], [1.76757768E12, 77.0]], "isOverall": false, "label": "90th percentile", "isController": false}, {"data": [[1.7675778E12, 269.0], [1.7675775E12, 415.0], [1.76757762E12, 1424.9800000000032], [1.76757756E12, 308.9800000000032], [1.76757774E12, 131.0], [1.76757768E12, 271.9800000000032]], "isOverall": false, "label": "99th percentile", "isController": false}, {"data": [[1.7675778E12, 59.0], [1.7675775E12, 82.0], [1.76757762E12, 418.0], [1.76757756E12, 62.0], [1.76757774E12, 59.0], [1.76757768E12, 56.0]], "isOverall": false, "label": "Median", "isController": false}, {"data": [[1.7675778E12, 92.0], [1.7675775E12, 182.0], [1.76757762E12, 927.0], [1.76757756E12, 136.0], [1.76757774E12, 87.0], [1.76757768E12, 87.0]], "isOverall": false, "label": "95th percentile", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.7675778E12, "title": "Response Time Percentiles Over Time (successful requests only)"}},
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
    data: {"result": {"minY": 24.0, "minX": 112.0, "maxY": 1667.5, "series": [{"data": [[112.0, 72.0], [177.0, 1667.5], [202.0, 72.0], [201.0, 629.0], [245.0, 605.5], [268.0, 65.0], [259.0, 78.5], [286.0, 92.0], [355.0, 62.0], [377.0, 93.5], [382.0, 126.0], [395.0, 82.5], [401.0, 83.0], [406.0, 80.0], [415.0, 93.0], [408.0, 72.0], [426.0, 71.0], [419.0, 70.0], [416.0, 93.0], [425.0, 58.0], [436.0, 89.0], [446.0, 114.0], [452.0, 87.0], [453.0, 80.0], [449.0, 64.0], [455.0, 54.5], [458.0, 65.0], [480.0, 88.0], [485.0, 77.0], [492.0, 80.0], [498.0, 80.0], [510.0, 89.5], [517.0, 94.0], [541.0, 79.0], [512.0, 66.0], [513.0, 483.0], [516.0, 606.0], [543.0, 69.0], [535.0, 74.0], [528.0, 79.0], [540.0, 81.0], [520.0, 83.0], [521.0, 72.0], [539.0, 81.5], [537.0, 78.0], [526.0, 87.0], [571.0, 80.0], [563.0, 74.0], [561.0, 60.5], [560.0, 247.0], [572.0, 73.0], [573.0, 67.0], [574.0, 80.0], [550.0, 83.0], [567.0, 82.0], [564.0, 71.0], [568.0, 82.5], [569.0, 366.0], [552.0, 77.0], [556.0, 72.0], [546.0, 75.0], [544.0, 608.0], [559.0, 71.0], [598.0, 83.0], [578.0, 88.0], [585.0, 85.0], [580.0, 85.5], [596.0, 335.0], [608.0, 81.0], [622.0, 72.0], [631.0, 63.0], [625.0, 70.0], [628.0, 63.0], [609.0, 70.0], [634.0, 199.0], [639.0, 57.0], [666.0, 74.0], [656.0, 72.0], [642.0, 67.5], [652.0, 70.0], [670.0, 66.0], [665.0, 67.0], [645.0, 67.0], [647.0, 416.0], [661.0, 608.0], [675.0, 62.0], [685.0, 69.0], [691.0, 58.0], [699.0, 61.0], [695.0, 59.0], [674.0, 67.0], [687.0, 60.0], [682.0, 61.0], [703.0, 315.0], [697.0, 64.0], [698.0, 63.0], [731.0, 57.0], [727.0, 60.0], [715.0, 60.0], [726.0, 62.0], [729.0, 59.0], [728.0, 55.0], [732.0, 63.0], [733.0, 64.0], [712.0, 58.0], [708.0, 63.0], [710.0, 403.0], [707.0, 480.5], [706.0, 388.0], [704.0, 60.0], [718.0, 482.0], [719.0, 61.0], [711.0, 66.0], [725.0, 59.0], [723.0, 438.0], [721.0, 459.0], [734.0, 55.0], [764.0, 60.0], [736.0, 114.0], [745.0, 72.0], [742.0, 71.0], [740.0, 58.0], [737.0, 65.0], [744.0, 60.0], [753.0, 56.0], [754.0, 58.0], [767.0, 56.0], [755.0, 55.0], [756.0, 59.0], [759.0, 61.0], [743.0, 432.0], [747.0, 107.0], [746.0, 62.5], [762.0, 61.0], [763.0, 62.0], [768.0, 61.0], [774.0, 61.0], [796.0, 61.0], [782.0, 60.0], [778.0, 60.0], [776.0, 58.0], [779.0, 418.0], [781.0, 60.0], [780.0, 62.0], [773.0, 61.0], [771.0, 72.0], [769.0, 64.0], [772.0, 61.0], [792.0, 59.0], [793.0, 56.0], [783.0, 443.0], [787.0, 143.0], [789.0, 56.0], [791.0, 62.0], [788.0, 55.0], [797.0, 60.0], [785.0, 64.0], [799.0, 60.0], [831.0, 102.0], [806.0, 60.0], [803.0, 67.0], [828.0, 56.0], [829.0, 58.0], [807.0, 56.0], [825.0, 54.0], [827.0, 58.0], [826.0, 56.0], [824.0, 56.0], [818.0, 367.0], [805.0, 107.0], [804.0, 58.0], [821.0, 95.0], [822.0, 59.0], [820.0, 60.0], [819.0, 59.0], [815.0, 64.0], [813.0, 58.0], [816.0, 56.0], [817.0, 55.0], [839.0, 55.0], [849.0, 405.0], [850.0, 66.0], [847.0, 367.0], [859.0, 263.0], [861.0, 57.0], [848.0, 56.0], [863.0, 56.0], [843.0, 58.0], [840.0, 58.0], [844.0, 57.0], [835.0, 57.0], [838.0, 55.0], [836.0, 58.0], [832.0, 56.0], [834.0, 57.0], [854.0, 56.0], [884.0, 56.0], [873.0, 404.0], [887.0, 249.5], [868.0, 55.0], [894.0, 55.0], [879.0, 55.0], [925.0, 330.0], [923.0, 263.5], [948.0, 401.5], [955.0, 372.0], [962.0, 326.0], [977.0, 397.0], [974.0, 281.0], [996.0, 259.0], [1067.0, 291.5], [1034.0, 407.5], [1032.0, 406.0]], "isOverall": false, "label": "Successes", "isController": false}, {"data": [[112.0, 50.0], [177.0, 1369.0], [201.0, 441.0], [245.0, 152.0], [268.0, 33.0], [259.0, 32.0], [286.0, 65.0], [355.0, 46.0], [377.0, 86.0], [382.0, 69.0], [395.0, 87.0], [406.0, 42.5], [415.0, 55.0], [408.0, 54.0], [426.0, 41.0], [419.0, 33.0], [416.0, 101.5], [425.0, 28.0], [436.0, 41.0], [446.0, 79.0], [452.0, 41.0], [453.0, 62.0], [449.0, 31.0], [455.0, 34.0], [458.0, 31.0], [480.0, 49.5], [485.0, 42.5], [492.0, 35.0], [498.0, 58.0], [510.0, 64.5], [517.0, 44.5], [541.0, 52.0], [512.0, 35.5], [513.0, 121.0], [516.0, 101.0], [543.0, 33.5], [535.0, 40.0], [528.0, 51.5], [540.0, 37.0], [520.0, 89.0], [521.0, 24.0], [539.0, 32.0], [537.0, 43.0], [526.0, 59.0], [571.0, 44.5], [563.0, 45.0], [561.0, 38.0], [560.0, 87.0], [572.0, 36.5], [573.0, 31.0], [574.0, 72.0], [550.0, 37.0], [567.0, 42.0], [564.0, 37.0], [568.0, 36.5], [569.0, 157.5], [552.0, 39.5], [556.0, 46.0], [546.0, 45.5], [544.0, 317.0], [559.0, 40.5], [598.0, 45.5], [578.0, 42.5], [585.0, 46.5], [580.0, 37.0], [596.0, 160.0], [608.0, 45.0], [622.0, 30.0], [631.0, 35.0], [625.0, 38.5], [628.0, 25.0], [609.0, 32.0], [634.0, 113.0], [639.0, 33.0], [666.0, 32.0], [656.0, 40.0], [642.0, 42.0], [652.0, 37.5], [670.0, 35.0], [665.0, 30.0], [645.0, 38.0], [647.0, 138.0], [661.0, 171.0], [675.0, 32.0], [685.0, 34.0], [691.0, 40.0], [699.0, 30.0], [695.0, 34.5], [674.0, 50.0], [687.0, 29.5], [682.0, 35.5], [703.0, 78.0], [697.0, 37.0], [698.0, 31.5], [731.0, 29.0], [727.0, 29.0], [715.0, 29.0], [726.0, 31.0], [729.0, 38.0], [728.0, 27.0], [732.0, 28.0], [733.0, 32.0], [712.0, 34.5], [708.0, 29.0], [710.0, 160.0], [707.0, 164.0], [706.0, 161.0], [704.0, 34.5], [718.0, 212.5], [719.0, 30.5], [711.0, 28.0], [725.0, 30.0], [723.0, 156.5], [721.0, 208.0], [734.0, 27.0], [764.0, 34.5], [736.0, 44.0], [745.0, 36.0], [742.0, 50.0], [740.0, 29.0], [737.0, 40.5], [744.0, 34.0], [753.0, 30.0], [754.0, 26.0], [767.0, 32.5], [755.0, 29.0], [756.0, 32.0], [759.0, 40.0], [743.0, 123.0], [747.0, 37.0], [746.0, 27.5], [762.0, 29.0], [763.0, 35.0], [768.0, 26.0], [774.0, 39.0], [796.0, 36.0], [782.0, 33.0], [778.0, 31.0], [776.0, 35.0], [779.0, 103.5], [781.0, 32.0], [780.0, 27.0], [773.0, 28.0], [771.0, 41.0], [769.0, 31.0], [772.0, 30.0], [792.0, 32.0], [793.0, 31.5], [783.0, 105.0], [787.0, 60.0], [789.0, 31.0], [791.0, 34.5], [788.0, 27.0], [797.0, 31.0], [785.0, 26.0], [799.0, 30.0], [831.0, 57.0], [806.0, 33.5], [803.0, 33.5], [828.0, 36.0], [829.0, 37.0], [807.0, 35.0], [825.0, 31.5], [827.0, 27.0], [826.0, 31.0], [824.0, 37.0], [818.0, 133.0], [805.0, 86.0], [804.0, 39.0], [821.0, 47.0], [822.0, 32.0], [820.0, 32.0], [819.0, 30.0], [815.0, 36.0], [813.0, 32.5], [816.0, 34.0], [817.0, 33.5], [839.0, 26.0], [849.0, 95.0], [850.0, 43.0], [847.0, 170.5], [859.0, 220.5], [861.0, 32.0], [848.0, 29.0], [863.0, 29.0], [843.0, 29.0], [840.0, 30.5], [844.0, 27.0], [835.0, 30.0], [838.0, 29.0], [836.0, 34.0], [832.0, 33.0], [834.0, 37.0], [854.0, 30.0], [884.0, 31.0], [873.0, 131.5], [887.0, 185.0], [868.0, 34.0], [894.0, 29.5], [879.0, 29.0], [925.0, 76.0], [923.0, 136.0], [948.0, 48.0], [955.0, 147.0], [962.0, 137.0], [977.0, 90.5], [974.0, 153.0], [996.0, 143.0], [1067.0, 129.0], [1034.0, 139.5], [1032.0, 109.0]], "isOverall": false, "label": "Failures", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 1000, "maxX": 1067.0, "title": "Response Time Vs Request"}},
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
    data: {"result": {"minY": 24.0, "minX": 112.0, "maxY": 1667.5, "series": [{"data": [[112.0, 72.0], [177.0, 1667.5], [202.0, 72.0], [201.0, 629.0], [245.0, 605.5], [268.0, 65.0], [259.0, 78.5], [286.0, 92.0], [355.0, 62.0], [377.0, 93.5], [382.0, 126.0], [395.0, 82.0], [401.0, 83.0], [406.0, 80.0], [415.0, 93.0], [408.0, 72.0], [426.0, 71.0], [419.0, 70.0], [416.0, 93.0], [425.0, 57.0], [436.0, 89.0], [446.0, 114.0], [452.0, 87.0], [453.0, 80.0], [449.0, 64.0], [455.0, 54.5], [458.0, 65.0], [480.0, 88.0], [485.0, 77.0], [492.0, 80.0], [498.0, 80.0], [510.0, 89.5], [517.0, 94.0], [541.0, 79.0], [512.0, 65.5], [513.0, 483.0], [516.0, 606.0], [543.0, 69.0], [535.0, 74.0], [528.0, 79.0], [540.0, 81.0], [520.0, 83.0], [521.0, 72.0], [539.0, 81.5], [537.0, 78.0], [526.0, 87.0], [571.0, 80.0], [563.0, 74.0], [561.0, 60.5], [560.0, 247.0], [572.0, 73.0], [573.0, 67.0], [574.0, 80.0], [550.0, 83.0], [567.0, 82.0], [564.0, 71.0], [568.0, 82.5], [569.0, 366.0], [552.0, 77.0], [556.0, 72.0], [546.0, 75.0], [544.0, 608.0], [559.0, 71.0], [598.0, 83.0], [578.0, 88.0], [585.0, 85.0], [580.0, 85.5], [596.0, 335.0], [608.0, 81.0], [622.0, 72.0], [631.0, 63.0], [625.0, 70.0], [628.0, 63.0], [609.0, 70.0], [634.0, 199.0], [639.0, 57.0], [666.0, 74.0], [656.0, 72.0], [642.0, 67.5], [652.0, 70.0], [670.0, 66.0], [665.0, 67.0], [645.0, 67.0], [647.0, 416.0], [661.0, 608.0], [675.0, 62.0], [685.0, 69.0], [691.0, 58.0], [699.0, 61.0], [695.0, 59.0], [674.0, 67.0], [687.0, 60.0], [682.0, 61.0], [703.0, 315.0], [697.0, 64.0], [698.0, 63.0], [731.0, 57.0], [727.0, 60.0], [715.0, 60.0], [726.0, 62.0], [729.0, 59.0], [728.0, 55.0], [732.0, 63.0], [733.0, 64.0], [712.0, 58.0], [708.0, 63.0], [710.0, 403.0], [707.0, 480.5], [706.0, 388.0], [704.0, 60.0], [718.0, 482.0], [719.0, 61.0], [711.0, 66.0], [725.0, 59.0], [723.0, 438.0], [721.0, 459.0], [734.0, 55.0], [764.0, 60.0], [736.0, 114.0], [745.0, 72.0], [742.0, 71.0], [740.0, 58.0], [737.0, 65.0], [744.0, 60.0], [753.0, 56.0], [754.0, 58.0], [767.0, 56.0], [755.0, 55.0], [756.0, 59.0], [759.0, 61.0], [743.0, 432.0], [747.0, 107.0], [746.0, 62.5], [762.0, 61.0], [763.0, 62.0], [768.0, 61.0], [774.0, 61.0], [796.0, 61.0], [782.0, 60.0], [778.0, 60.0], [776.0, 58.0], [779.0, 418.0], [781.0, 60.0], [780.0, 62.0], [773.0, 61.0], [771.0, 72.0], [769.0, 64.0], [772.0, 61.0], [792.0, 59.0], [793.0, 56.0], [783.0, 443.0], [787.0, 143.0], [789.0, 56.0], [791.0, 62.0], [788.0, 55.0], [797.0, 60.0], [785.0, 64.0], [799.0, 60.0], [831.0, 102.0], [806.0, 60.0], [803.0, 67.0], [828.0, 56.0], [829.0, 58.0], [807.0, 56.0], [825.0, 54.0], [827.0, 58.0], [826.0, 56.0], [824.0, 56.0], [818.0, 367.0], [805.0, 107.0], [804.0, 58.0], [821.0, 95.0], [822.0, 59.0], [820.0, 60.0], [819.0, 59.0], [815.0, 64.0], [813.0, 58.0], [816.0, 56.0], [817.0, 55.0], [839.0, 55.0], [849.0, 405.0], [850.0, 66.0], [847.0, 367.0], [859.0, 263.0], [861.0, 57.0], [848.0, 56.0], [863.0, 56.0], [843.0, 58.0], [840.0, 58.0], [844.0, 57.0], [835.0, 57.0], [838.0, 55.0], [836.0, 58.0], [832.0, 56.0], [834.0, 57.0], [854.0, 56.0], [884.0, 56.0], [873.0, 404.0], [887.0, 249.5], [868.0, 55.0], [894.0, 55.0], [879.0, 55.0], [925.0, 330.0], [923.0, 263.5], [948.0, 401.5], [955.0, 372.0], [962.0, 326.0], [977.0, 397.0], [974.0, 281.0], [996.0, 259.0], [1067.0, 291.5], [1034.0, 407.5], [1032.0, 406.0]], "isOverall": false, "label": "Successes", "isController": false}, {"data": [[112.0, 50.0], [177.0, 1369.0], [201.0, 441.0], [245.0, 152.0], [268.0, 33.0], [259.0, 32.0], [286.0, 65.0], [355.0, 46.0], [377.0, 86.0], [382.0, 69.0], [395.0, 87.0], [406.0, 42.5], [415.0, 55.0], [408.0, 54.0], [426.0, 41.0], [419.0, 33.0], [416.0, 101.5], [425.0, 28.0], [436.0, 41.0], [446.0, 79.0], [452.0, 41.0], [453.0, 62.0], [449.0, 31.0], [455.0, 34.0], [458.0, 31.0], [480.0, 49.0], [485.0, 42.5], [492.0, 35.0], [498.0, 58.0], [510.0, 64.5], [517.0, 44.5], [541.0, 52.0], [512.0, 35.5], [513.0, 121.0], [516.0, 101.0], [543.0, 33.5], [535.0, 40.0], [528.0, 51.5], [540.0, 37.0], [520.0, 89.0], [521.0, 24.0], [539.0, 32.0], [537.0, 43.0], [526.0, 59.0], [571.0, 44.5], [563.0, 45.0], [561.0, 38.0], [560.0, 87.0], [572.0, 36.5], [573.0, 31.0], [574.0, 72.0], [550.0, 37.0], [567.0, 42.0], [564.0, 37.0], [568.0, 36.5], [569.0, 157.5], [552.0, 39.5], [556.0, 46.0], [546.0, 45.5], [544.0, 317.0], [559.0, 40.5], [598.0, 45.5], [578.0, 42.5], [585.0, 46.5], [580.0, 37.0], [596.0, 160.0], [608.0, 45.0], [622.0, 30.0], [631.0, 35.0], [625.0, 38.5], [628.0, 25.0], [609.0, 32.0], [634.0, 113.0], [639.0, 33.0], [666.0, 32.0], [656.0, 40.0], [642.0, 42.0], [652.0, 37.5], [670.0, 35.0], [665.0, 30.0], [645.0, 38.0], [647.0, 138.0], [661.0, 171.0], [675.0, 32.0], [685.0, 34.0], [691.0, 40.0], [699.0, 30.0], [695.0, 34.5], [674.0, 50.0], [687.0, 29.5], [682.0, 35.5], [703.0, 78.0], [697.0, 37.0], [698.0, 31.5], [731.0, 29.0], [727.0, 29.0], [715.0, 29.0], [726.0, 31.0], [729.0, 37.0], [728.0, 27.0], [732.0, 28.0], [733.0, 32.0], [712.0, 34.5], [708.0, 29.0], [710.0, 160.0], [707.0, 164.0], [706.0, 161.0], [704.0, 34.5], [718.0, 212.5], [719.0, 30.5], [711.0, 28.0], [725.0, 30.0], [723.0, 156.5], [721.0, 208.0], [734.0, 27.0], [764.0, 34.5], [736.0, 44.0], [745.0, 35.0], [742.0, 50.0], [740.0, 29.0], [737.0, 40.5], [744.0, 34.0], [753.0, 30.0], [754.0, 26.0], [767.0, 32.5], [755.0, 29.0], [756.0, 32.0], [759.0, 40.0], [743.0, 123.0], [747.0, 37.0], [746.0, 27.5], [762.0, 29.0], [763.0, 35.0], [768.0, 26.0], [774.0, 39.0], [796.0, 36.0], [782.0, 33.0], [778.0, 31.0], [776.0, 35.0], [779.0, 103.5], [781.0, 32.0], [780.0, 27.0], [773.0, 28.0], [771.0, 41.0], [769.0, 31.0], [772.0, 30.0], [792.0, 32.0], [793.0, 31.5], [783.0, 105.0], [787.0, 59.0], [789.0, 31.0], [791.0, 34.5], [788.0, 27.0], [797.0, 31.0], [785.0, 26.0], [799.0, 30.0], [831.0, 57.0], [806.0, 33.5], [803.0, 33.5], [828.0, 36.0], [829.0, 37.0], [807.0, 35.0], [825.0, 31.5], [827.0, 27.0], [826.0, 31.0], [824.0, 37.0], [818.0, 133.0], [805.0, 86.0], [804.0, 39.0], [821.0, 47.0], [822.0, 32.0], [820.0, 32.0], [819.0, 30.0], [815.0, 36.0], [813.0, 32.5], [816.0, 34.0], [817.0, 33.5], [839.0, 26.0], [849.0, 95.0], [850.0, 43.0], [847.0, 170.5], [859.0, 220.5], [861.0, 32.0], [848.0, 29.0], [863.0, 29.0], [843.0, 29.0], [840.0, 30.5], [844.0, 27.0], [835.0, 30.0], [838.0, 29.0], [836.0, 34.0], [832.0, 33.0], [834.0, 37.0], [854.0, 30.0], [884.0, 31.0], [873.0, 131.5], [887.0, 185.0], [868.0, 34.0], [894.0, 29.5], [879.0, 29.0], [925.0, 76.0], [923.0, 136.0], [948.0, 48.0], [955.0, 147.0], [962.0, 137.0], [977.0, 90.5], [974.0, 153.0], [996.0, 143.0], [1067.0, 129.0], [1034.0, 139.5], [1032.0, 109.0]], "isOverall": false, "label": "Failures", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 1000, "maxX": 1067.0, "title": "Latencies Vs Request"}},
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
        data: {"result": {"minY": 269.78333333333336, "minX": 1.7675775E12, "maxY": 790.7833333333333, "series": [{"data": [[1.7675778E12, 269.78333333333336], [1.7675775E12, 413.8833333333333], [1.76757762E12, 581.7166666666667], [1.76757756E12, 647.5], [1.76757774E12, 790.7833333333333], [1.76757768E12, 683.1833333333333]], "isOverall": false, "label": "hitsPerSecond", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.7675778E12, "title": "Hits Per Second"}},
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
        data: {"result": {"minY": 2.7666666666666666, "minX": 1.7675775E12, "maxY": 782.5666666666667, "series": [{"data": [[1.7675778E12, 267.85], [1.7675775E12, 408.9], [1.76757762E12, 570.7], [1.76757756E12, 641.1666666666666], [1.76757774E12, 782.5666666666667], [1.76757768E12, 680.8833333333333]], "isOverall": false, "label": "200", "isController": false}, {"data": [[1.7675778E12, 2.7666666666666666], [1.7675775E12, 4.15], [1.76757762E12, 6.016666666666667], [1.76757756E12, 6.333333333333333], [1.76757774E12, 8.2], [1.76757768E12, 7.316666666666666]], "isOverall": false, "label": "422", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.7675778E12, "title": "Codes Per Second"}},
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
        data: {"result": {"minY": 2.7666666666666666, "minX": 1.7675775E12, "maxY": 782.5666666666667, "series": [{"data": [[1.7675778E12, 267.85], [1.7675775E12, 408.9], [1.76757762E12, 570.7], [1.76757756E12, 641.1666666666666], [1.76757774E12, 782.5666666666667], [1.76757768E12, 680.8833333333333]], "isOverall": false, "label": "get_network-success", "isController": false}, {"data": [[1.7675778E12, 2.7666666666666666], [1.7675775E12, 4.15], [1.76757762E12, 6.016666666666667], [1.76757756E12, 6.333333333333333], [1.76757774E12, 8.2], [1.76757768E12, 7.316666666666666]], "isOverall": false, "label": "get_network-failure", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.7675778E12, "title": "Transactions Per Second"}},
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
        data: {"result": {"minY": 2.7666666666666666, "minX": 1.7675775E12, "maxY": 782.5666666666667, "series": [{"data": [[1.7675778E12, 267.85], [1.7675775E12, 408.9], [1.76757762E12, 570.7], [1.76757756E12, 641.1666666666666], [1.76757774E12, 782.5666666666667], [1.76757768E12, 680.8833333333333]], "isOverall": false, "label": "Transaction-success", "isController": false}, {"data": [[1.7675778E12, 2.7666666666666666], [1.7675775E12, 4.15], [1.76757762E12, 6.016666666666667], [1.76757756E12, 6.333333333333333], [1.76757774E12, 8.2], [1.76757768E12, 7.316666666666666]], "isOverall": false, "label": "Transaction-failure", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.7675778E12, "title": "Total Transactions Per Second"}},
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

