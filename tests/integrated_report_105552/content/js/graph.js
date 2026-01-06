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
        data: {"result": {"minY": 19.0, "minX": 0.0, "maxY": 6883.0, "series": [{"data": [[0.0, 19.0], [0.1, 27.0], [0.2, 31.0], [0.3, 33.0], [0.4, 35.0], [0.5, 36.0], [0.6, 36.0], [0.7, 37.0], [0.8, 38.0], [0.9, 38.0], [1.0, 39.0], [1.1, 39.0], [1.2, 39.0], [1.3, 40.0], [1.4, 40.0], [1.5, 40.0], [1.6, 41.0], [1.7, 41.0], [1.8, 41.0], [1.9, 41.0], [2.0, 42.0], [2.1, 42.0], [2.2, 42.0], [2.3, 42.0], [2.4, 42.0], [2.5, 43.0], [2.6, 43.0], [2.7, 43.0], [2.8, 43.0], [2.9, 43.0], [3.0, 43.0], [3.1, 44.0], [3.2, 44.0], [3.3, 44.0], [3.4, 44.0], [3.5, 44.0], [3.6, 44.0], [3.7, 44.0], [3.8, 45.0], [3.9, 45.0], [4.0, 45.0], [4.1, 45.0], [4.2, 45.0], [4.3, 45.0], [4.4, 45.0], [4.5, 46.0], [4.6, 46.0], [4.7, 46.0], [4.8, 46.0], [4.9, 46.0], [5.0, 46.0], [5.1, 46.0], [5.2, 46.0], [5.3, 46.0], [5.4, 47.0], [5.5, 47.0], [5.6, 47.0], [5.7, 47.0], [5.8, 47.0], [5.9, 47.0], [6.0, 47.0], [6.1, 47.0], [6.2, 47.0], [6.3, 47.0], [6.4, 48.0], [6.5, 48.0], [6.6, 48.0], [6.7, 48.0], [6.8, 48.0], [6.9, 48.0], [7.0, 48.0], [7.1, 48.0], [7.2, 48.0], [7.3, 48.0], [7.4, 48.0], [7.5, 49.0], [7.6, 49.0], [7.7, 49.0], [7.8, 49.0], [7.9, 49.0], [8.0, 49.0], [8.1, 49.0], [8.2, 49.0], [8.3, 49.0], [8.4, 49.0], [8.5, 49.0], [8.6, 49.0], [8.7, 50.0], [8.8, 50.0], [8.9, 50.0], [9.0, 50.0], [9.1, 50.0], [9.2, 50.0], [9.3, 50.0], [9.4, 50.0], [9.5, 50.0], [9.6, 50.0], [9.7, 50.0], [9.8, 50.0], [9.9, 50.0], [10.0, 51.0], [10.1, 51.0], [10.2, 51.0], [10.3, 51.0], [10.4, 51.0], [10.5, 51.0], [10.6, 51.0], [10.7, 51.0], [10.8, 51.0], [10.9, 51.0], [11.0, 51.0], [11.1, 51.0], [11.2, 51.0], [11.3, 51.0], [11.4, 51.0], [11.5, 52.0], [11.6, 52.0], [11.7, 52.0], [11.8, 52.0], [11.9, 52.0], [12.0, 52.0], [12.1, 52.0], [12.2, 52.0], [12.3, 52.0], [12.4, 52.0], [12.5, 52.0], [12.6, 52.0], [12.7, 52.0], [12.8, 52.0], [12.9, 52.0], [13.0, 53.0], [13.1, 53.0], [13.2, 53.0], [13.3, 53.0], [13.4, 53.0], [13.5, 53.0], [13.6, 53.0], [13.7, 53.0], [13.8, 53.0], [13.9, 53.0], [14.0, 53.0], [14.1, 53.0], [14.2, 53.0], [14.3, 53.0], [14.4, 53.0], [14.5, 53.0], [14.6, 53.0], [14.7, 54.0], [14.8, 54.0], [14.9, 54.0], [15.0, 54.0], [15.1, 54.0], [15.2, 54.0], [15.3, 54.0], [15.4, 54.0], [15.5, 54.0], [15.6, 54.0], [15.7, 54.0], [15.8, 54.0], [15.9, 54.0], [16.0, 54.0], [16.1, 54.0], [16.2, 54.0], [16.3, 55.0], [16.4, 55.0], [16.5, 55.0], [16.6, 55.0], [16.7, 55.0], [16.8, 55.0], [16.9, 55.0], [17.0, 55.0], [17.1, 55.0], [17.2, 55.0], [17.3, 55.0], [17.4, 55.0], [17.5, 55.0], [17.6, 55.0], [17.7, 55.0], [17.8, 55.0], [17.9, 55.0], [18.0, 55.0], [18.1, 56.0], [18.2, 56.0], [18.3, 56.0], [18.4, 56.0], [18.5, 56.0], [18.6, 56.0], [18.7, 56.0], [18.8, 56.0], [18.9, 56.0], [19.0, 56.0], [19.1, 56.0], [19.2, 56.0], [19.3, 56.0], [19.4, 56.0], [19.5, 56.0], [19.6, 56.0], [19.7, 56.0], [19.8, 56.0], [19.9, 56.0], [20.0, 57.0], [20.1, 57.0], [20.2, 57.0], [20.3, 57.0], [20.4, 57.0], [20.5, 57.0], [20.6, 57.0], [20.7, 57.0], [20.8, 57.0], [20.9, 57.0], [21.0, 57.0], [21.1, 57.0], [21.2, 57.0], [21.3, 57.0], [21.4, 57.0], [21.5, 57.0], [21.6, 57.0], [21.7, 57.0], [21.8, 57.0], [21.9, 58.0], [22.0, 58.0], [22.1, 58.0], [22.2, 58.0], [22.3, 58.0], [22.4, 58.0], [22.5, 58.0], [22.6, 58.0], [22.7, 58.0], [22.8, 58.0], [22.9, 58.0], [23.0, 58.0], [23.1, 58.0], [23.2, 58.0], [23.3, 58.0], [23.4, 58.0], [23.5, 58.0], [23.6, 58.0], [23.7, 58.0], [23.8, 58.0], [23.9, 59.0], [24.0, 59.0], [24.1, 59.0], [24.2, 59.0], [24.3, 59.0], [24.4, 59.0], [24.5, 59.0], [24.6, 59.0], [24.7, 59.0], [24.8, 59.0], [24.9, 59.0], [25.0, 59.0], [25.1, 59.0], [25.2, 59.0], [25.3, 59.0], [25.4, 59.0], [25.5, 59.0], [25.6, 59.0], [25.7, 59.0], [25.8, 59.0], [25.9, 60.0], [26.0, 60.0], [26.1, 60.0], [26.2, 60.0], [26.3, 60.0], [26.4, 60.0], [26.5, 60.0], [26.6, 60.0], [26.7, 60.0], [26.8, 60.0], [26.9, 60.0], [27.0, 60.0], [27.1, 60.0], [27.2, 60.0], [27.3, 60.0], [27.4, 60.0], [27.5, 60.0], [27.6, 60.0], [27.7, 60.0], [27.8, 60.0], [27.9, 60.0], [28.0, 61.0], [28.1, 61.0], [28.2, 61.0], [28.3, 61.0], [28.4, 61.0], [28.5, 61.0], [28.6, 61.0], [28.7, 61.0], [28.8, 61.0], [28.9, 61.0], [29.0, 61.0], [29.1, 61.0], [29.2, 61.0], [29.3, 61.0], [29.4, 61.0], [29.5, 61.0], [29.6, 61.0], [29.7, 61.0], [29.8, 61.0], [29.9, 61.0], [30.0, 61.0], [30.1, 62.0], [30.2, 62.0], [30.3, 62.0], [30.4, 62.0], [30.5, 62.0], [30.6, 62.0], [30.7, 62.0], [30.8, 62.0], [30.9, 62.0], [31.0, 62.0], [31.1, 62.0], [31.2, 62.0], [31.3, 62.0], [31.4, 62.0], [31.5, 62.0], [31.6, 62.0], [31.7, 62.0], [31.8, 62.0], [31.9, 62.0], [32.0, 62.0], [32.1, 62.0], [32.2, 63.0], [32.3, 63.0], [32.4, 63.0], [32.5, 63.0], [32.6, 63.0], [32.7, 63.0], [32.8, 63.0], [32.9, 63.0], [33.0, 63.0], [33.1, 63.0], [33.2, 63.0], [33.3, 63.0], [33.4, 63.0], [33.5, 63.0], [33.6, 63.0], [33.7, 63.0], [33.8, 63.0], [33.9, 63.0], [34.0, 63.0], [34.1, 63.0], [34.2, 63.0], [34.3, 64.0], [34.4, 64.0], [34.5, 64.0], [34.6, 64.0], [34.7, 64.0], [34.8, 64.0], [34.9, 64.0], [35.0, 64.0], [35.1, 64.0], [35.2, 64.0], [35.3, 64.0], [35.4, 64.0], [35.5, 64.0], [35.6, 64.0], [35.7, 64.0], [35.8, 64.0], [35.9, 64.0], [36.0, 64.0], [36.1, 64.0], [36.2, 65.0], [36.3, 65.0], [36.4, 65.0], [36.5, 65.0], [36.6, 65.0], [36.7, 65.0], [36.8, 65.0], [36.9, 65.0], [37.0, 65.0], [37.1, 65.0], [37.2, 65.0], [37.3, 65.0], [37.4, 65.0], [37.5, 65.0], [37.6, 65.0], [37.7, 65.0], [37.8, 65.0], [37.9, 65.0], [38.0, 65.0], [38.1, 65.0], [38.2, 65.0], [38.3, 66.0], [38.4, 66.0], [38.5, 66.0], [38.6, 66.0], [38.7, 66.0], [38.8, 66.0], [38.9, 66.0], [39.0, 66.0], [39.1, 66.0], [39.2, 66.0], [39.3, 66.0], [39.4, 66.0], [39.5, 66.0], [39.6, 66.0], [39.7, 66.0], [39.8, 66.0], [39.9, 66.0], [40.0, 66.0], [40.1, 66.0], [40.2, 66.0], [40.3, 67.0], [40.4, 67.0], [40.5, 67.0], [40.6, 67.0], [40.7, 67.0], [40.8, 67.0], [40.9, 67.0], [41.0, 67.0], [41.1, 67.0], [41.2, 67.0], [41.3, 67.0], [41.4, 67.0], [41.5, 67.0], [41.6, 67.0], [41.7, 67.0], [41.8, 67.0], [41.9, 67.0], [42.0, 67.0], [42.1, 67.0], [42.2, 67.0], [42.3, 68.0], [42.4, 68.0], [42.5, 68.0], [42.6, 68.0], [42.7, 68.0], [42.8, 68.0], [42.9, 68.0], [43.0, 68.0], [43.1, 68.0], [43.2, 68.0], [43.3, 68.0], [43.4, 68.0], [43.5, 68.0], [43.6, 68.0], [43.7, 68.0], [43.8, 68.0], [43.9, 68.0], [44.0, 68.0], [44.1, 68.0], [44.2, 68.0], [44.3, 69.0], [44.4, 69.0], [44.5, 69.0], [44.6, 69.0], [44.7, 69.0], [44.8, 69.0], [44.9, 69.0], [45.0, 69.0], [45.1, 69.0], [45.2, 69.0], [45.3, 69.0], [45.4, 69.0], [45.5, 69.0], [45.6, 69.0], [45.7, 69.0], [45.8, 69.0], [45.9, 69.0], [46.0, 69.0], [46.1, 70.0], [46.2, 70.0], [46.3, 70.0], [46.4, 70.0], [46.5, 70.0], [46.6, 70.0], [46.7, 70.0], [46.8, 70.0], [46.9, 70.0], [47.0, 70.0], [47.1, 70.0], [47.2, 70.0], [47.3, 70.0], [47.4, 70.0], [47.5, 70.0], [47.6, 70.0], [47.7, 70.0], [47.8, 70.0], [47.9, 71.0], [48.0, 71.0], [48.1, 71.0], [48.2, 71.0], [48.3, 71.0], [48.4, 71.0], [48.5, 71.0], [48.6, 71.0], [48.7, 71.0], [48.8, 71.0], [48.9, 71.0], [49.0, 71.0], [49.1, 71.0], [49.2, 71.0], [49.3, 71.0], [49.4, 71.0], [49.5, 71.0], [49.6, 72.0], [49.7, 72.0], [49.8, 72.0], [49.9, 72.0], [50.0, 72.0], [50.1, 72.0], [50.2, 72.0], [50.3, 72.0], [50.4, 72.0], [50.5, 72.0], [50.6, 72.0], [50.7, 72.0], [50.8, 72.0], [50.9, 72.0], [51.0, 72.0], [51.1, 72.0], [51.2, 72.0], [51.3, 73.0], [51.4, 73.0], [51.5, 73.0], [51.6, 73.0], [51.7, 73.0], [51.8, 73.0], [51.9, 73.0], [52.0, 73.0], [52.1, 73.0], [52.2, 73.0], [52.3, 73.0], [52.4, 73.0], [52.5, 73.0], [52.6, 73.0], [52.7, 73.0], [52.8, 73.0], [52.9, 74.0], [53.0, 74.0], [53.1, 74.0], [53.2, 74.0], [53.3, 74.0], [53.4, 74.0], [53.5, 74.0], [53.6, 74.0], [53.7, 74.0], [53.8, 74.0], [53.9, 74.0], [54.0, 74.0], [54.1, 74.0], [54.2, 74.0], [54.3, 74.0], [54.4, 75.0], [54.5, 75.0], [54.6, 75.0], [54.7, 75.0], [54.8, 75.0], [54.9, 75.0], [55.0, 75.0], [55.1, 75.0], [55.2, 75.0], [55.3, 75.0], [55.4, 75.0], [55.5, 75.0], [55.6, 75.0], [55.7, 75.0], [55.8, 76.0], [55.9, 76.0], [56.0, 76.0], [56.1, 76.0], [56.2, 76.0], [56.3, 76.0], [56.4, 76.0], [56.5, 76.0], [56.6, 76.0], [56.7, 76.0], [56.8, 76.0], [56.9, 76.0], [57.0, 76.0], [57.1, 77.0], [57.2, 77.0], [57.3, 77.0], [57.4, 77.0], [57.5, 77.0], [57.6, 77.0], [57.7, 77.0], [57.8, 77.0], [57.9, 77.0], [58.0, 77.0], [58.1, 77.0], [58.2, 77.0], [58.3, 77.0], [58.4, 78.0], [58.5, 78.0], [58.6, 78.0], [58.7, 78.0], [58.8, 78.0], [58.9, 78.0], [59.0, 78.0], [59.1, 78.0], [59.2, 78.0], [59.3, 78.0], [59.4, 78.0], [59.5, 78.0], [59.6, 79.0], [59.7, 79.0], [59.8, 79.0], [59.9, 79.0], [60.0, 79.0], [60.1, 79.0], [60.2, 79.0], [60.3, 79.0], [60.4, 79.0], [60.5, 79.0], [60.6, 79.0], [60.7, 79.0], [60.8, 80.0], [60.9, 80.0], [61.0, 80.0], [61.1, 80.0], [61.2, 80.0], [61.3, 80.0], [61.4, 80.0], [61.5, 80.0], [61.6, 80.0], [61.7, 80.0], [61.8, 80.0], [61.9, 80.0], [62.0, 81.0], [62.1, 81.0], [62.2, 81.0], [62.3, 81.0], [62.4, 81.0], [62.5, 81.0], [62.6, 81.0], [62.7, 81.0], [62.8, 81.0], [62.9, 81.0], [63.0, 82.0], [63.1, 82.0], [63.2, 82.0], [63.3, 82.0], [63.4, 82.0], [63.5, 82.0], [63.6, 82.0], [63.7, 82.0], [63.8, 82.0], [63.9, 82.0], [64.0, 83.0], [64.1, 83.0], [64.2, 83.0], [64.3, 83.0], [64.4, 83.0], [64.5, 83.0], [64.6, 83.0], [64.7, 83.0], [64.8, 83.0], [64.9, 84.0], [65.0, 84.0], [65.1, 84.0], [65.2, 84.0], [65.3, 84.0], [65.4, 84.0], [65.5, 84.0], [65.6, 84.0], [65.7, 84.0], [65.8, 85.0], [65.9, 85.0], [66.0, 85.0], [66.1, 85.0], [66.2, 85.0], [66.3, 85.0], [66.4, 85.0], [66.5, 85.0], [66.6, 86.0], [66.7, 86.0], [66.8, 86.0], [66.9, 86.0], [67.0, 86.0], [67.1, 86.0], [67.2, 86.0], [67.3, 86.0], [67.4, 87.0], [67.5, 87.0], [67.6, 87.0], [67.7, 87.0], [67.8, 87.0], [67.9, 87.0], [68.0, 87.0], [68.1, 87.0], [68.2, 88.0], [68.3, 88.0], [68.4, 88.0], [68.5, 88.0], [68.6, 88.0], [68.7, 88.0], [68.8, 89.0], [68.9, 89.0], [69.0, 89.0], [69.1, 89.0], [69.2, 89.0], [69.3, 89.0], [69.4, 89.0], [69.5, 90.0], [69.6, 90.0], [69.7, 90.0], [69.8, 90.0], [69.9, 90.0], [70.0, 90.0], [70.1, 91.0], [70.2, 91.0], [70.3, 91.0], [70.4, 91.0], [70.5, 91.0], [70.6, 91.0], [70.7, 92.0], [70.8, 92.0], [70.9, 92.0], [71.0, 92.0], [71.1, 92.0], [71.2, 92.0], [71.3, 93.0], [71.4, 93.0], [71.5, 93.0], [71.6, 93.0], [71.7, 93.0], [71.8, 94.0], [71.9, 94.0], [72.0, 94.0], [72.1, 94.0], [72.2, 94.0], [72.3, 95.0], [72.4, 95.0], [72.5, 95.0], [72.6, 95.0], [72.7, 95.0], [72.8, 96.0], [72.9, 96.0], [73.0, 96.0], [73.1, 96.0], [73.2, 96.0], [73.3, 97.0], [73.4, 97.0], [73.5, 97.0], [73.6, 97.0], [73.7, 98.0], [73.8, 98.0], [73.9, 98.0], [74.0, 98.0], [74.1, 99.0], [74.2, 99.0], [74.3, 99.0], [74.4, 99.0], [74.5, 100.0], [74.6, 100.0], [74.7, 100.0], [74.8, 100.0], [74.9, 101.0], [75.0, 101.0], [75.1, 101.0], [75.2, 102.0], [75.3, 102.0], [75.4, 102.0], [75.5, 102.0], [75.6, 103.0], [75.7, 103.0], [75.8, 103.0], [75.9, 104.0], [76.0, 104.0], [76.1, 104.0], [76.2, 105.0], [76.3, 105.0], [76.4, 105.0], [76.5, 105.0], [76.6, 106.0], [76.7, 106.0], [76.8, 106.0], [76.9, 107.0], [77.0, 107.0], [77.1, 107.0], [77.2, 108.0], [77.3, 108.0], [77.4, 108.0], [77.5, 109.0], [77.6, 109.0], [77.7, 110.0], [77.8, 110.0], [77.9, 110.0], [78.0, 111.0], [78.1, 111.0], [78.2, 112.0], [78.3, 112.0], [78.4, 113.0], [78.5, 113.0], [78.6, 114.0], [78.7, 114.0], [78.8, 115.0], [78.9, 115.0], [79.0, 116.0], [79.1, 116.0], [79.2, 116.0], [79.3, 117.0], [79.4, 117.0], [79.5, 118.0], [79.6, 118.0], [79.7, 119.0], [79.8, 120.0], [79.9, 120.0], [80.0, 121.0], [80.1, 121.0], [80.2, 122.0], [80.3, 122.0], [80.4, 123.0], [80.5, 123.0], [80.6, 124.0], [80.7, 125.0], [80.8, 125.0], [80.9, 126.0], [81.0, 126.0], [81.1, 127.0], [81.2, 128.0], [81.3, 128.0], [81.4, 129.0], [81.5, 130.0], [81.6, 130.0], [81.7, 131.0], [81.8, 132.0], [81.9, 132.0], [82.0, 133.0], [82.1, 134.0], [82.2, 134.0], [82.3, 135.0], [82.4, 136.0], [82.5, 136.0], [82.6, 137.0], [82.7, 138.0], [82.8, 139.0], [82.9, 139.0], [83.0, 140.0], [83.1, 141.0], [83.2, 142.0], [83.3, 143.0], [83.4, 143.0], [83.5, 144.0], [83.6, 145.0], [83.7, 146.0], [83.8, 146.0], [83.9, 147.0], [84.0, 148.0], [84.1, 149.0], [84.2, 150.0], [84.3, 150.0], [84.4, 151.0], [84.5, 152.0], [84.6, 153.0], [84.7, 154.0], [84.8, 155.0], [84.9, 156.0], [85.0, 157.0], [85.1, 158.0], [85.2, 159.0], [85.3, 160.0], [85.4, 161.0], [85.5, 161.0], [85.6, 162.0], [85.7, 163.0], [85.8, 164.0], [85.9, 165.0], [86.0, 167.0], [86.1, 168.0], [86.2, 169.0], [86.3, 170.0], [86.4, 171.0], [86.5, 172.0], [86.6, 173.0], [86.7, 174.0], [86.8, 175.0], [86.9, 176.0], [87.0, 178.0], [87.1, 179.0], [87.2, 180.0], [87.3, 181.0], [87.4, 183.0], [87.5, 184.0], [87.6, 185.0], [87.7, 186.0], [87.8, 187.0], [87.9, 188.0], [88.0, 190.0], [88.1, 191.0], [88.2, 192.0], [88.3, 194.0], [88.4, 195.0], [88.5, 196.0], [88.6, 197.0], [88.7, 198.0], [88.8, 199.0], [88.9, 200.0], [89.0, 202.0], [89.1, 203.0], [89.2, 204.0], [89.3, 205.0], [89.4, 207.0], [89.5, 208.0], [89.6, 209.0], [89.7, 211.0], [89.8, 212.0], [89.9, 213.0], [90.0, 215.0], [90.1, 216.0], [90.2, 218.0], [90.3, 219.0], [90.4, 221.0], [90.5, 222.0], [90.6, 224.0], [90.7, 226.0], [90.8, 227.0], [90.9, 229.0], [91.0, 231.0], [91.1, 233.0], [91.2, 235.0], [91.3, 237.0], [91.4, 239.0], [91.5, 241.0], [91.6, 243.0], [91.7, 245.0], [91.8, 247.0], [91.9, 249.0], [92.0, 252.0], [92.1, 254.0], [92.2, 256.0], [92.3, 259.0], [92.4, 261.0], [92.5, 264.0], [92.6, 266.0], [92.7, 269.0], [92.8, 272.0], [92.9, 275.0], [93.0, 278.0], [93.1, 281.0], [93.2, 285.0], [93.3, 287.0], [93.4, 290.0], [93.5, 294.0], [93.6, 297.0], [93.7, 300.0], [93.8, 304.0], [93.9, 308.0], [94.0, 311.0], [94.1, 314.0], [94.2, 318.0], [94.3, 321.0], [94.4, 325.0], [94.5, 329.0], [94.6, 333.0], [94.7, 337.0], [94.8, 341.0], [94.9, 345.0], [95.0, 350.0], [95.1, 355.0], [95.2, 360.0], [95.3, 364.0], [95.4, 370.0], [95.5, 375.0], [95.6, 381.0], [95.7, 388.0], [95.8, 394.0], [95.9, 400.0], [96.0, 408.0], [96.1, 415.0], [96.2, 423.0], [96.3, 432.0], [96.4, 439.0], [96.5, 447.0], [96.6, 455.0], [96.7, 464.0], [96.8, 473.0], [96.9, 483.0], [97.0, 493.0], [97.1, 502.0], [97.2, 513.0], [97.3, 524.0], [97.4, 535.0], [97.5, 547.0], [97.6, 559.0], [97.7, 573.0], [97.8, 587.0], [97.9, 603.0], [98.0, 620.0], [98.1, 639.0], [98.2, 658.0], [98.3, 684.0], [98.4, 709.0], [98.5, 740.0], [98.6, 779.0], [98.7, 824.0], [98.8, 861.0], [98.9, 906.0], [99.0, 951.0], [99.1, 1009.0], [99.2, 1066.0], [99.3, 1158.0], [99.4, 1268.0], [99.5, 1401.0], [99.6, 1573.0], [99.7, 1814.0], [99.8, 2182.0], [99.9, 4803.0]], "isOverall": false, "label": "get_network", "isController": false}], "supportsControllersDiscrimination": true, "maxX": 100.0, "title": "Response Time Percentiles"}},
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
        data: {"result": {"minY": 1.0, "minX": 0.0, "maxY": 137434.0, "series": [{"data": [[0.0, 137434.0], [600.0, 910.0], [700.0, 500.0], [800.0, 454.0], [900.0, 375.0], [1000.0, 308.0], [1100.0, 163.0], [1200.0, 170.0], [1300.0, 123.0], [1400.0, 110.0], [1500.0, 104.0], [1600.0, 73.0], [1700.0, 73.0], [1800.0, 60.0], [1900.0, 67.0], [2000.0, 40.0], [2100.0, 34.0], [2300.0, 19.0], [2200.0, 20.0], [2400.0, 11.0], [2500.0, 7.0], [2600.0, 8.0], [2700.0, 4.0], [2800.0, 6.0], [2900.0, 11.0], [3000.0, 6.0], [3100.0, 3.0], [3300.0, 5.0], [3200.0, 5.0], [3400.0, 3.0], [3500.0, 5.0], [3600.0, 10.0], [3700.0, 3.0], [3800.0, 3.0], [3900.0, 9.0], [4000.0, 2.0], [4100.0, 1.0], [4300.0, 1.0], [4400.0, 5.0], [4500.0, 3.0], [4600.0, 7.0], [4700.0, 21.0], [4800.0, 49.0], [4900.0, 31.0], [5100.0, 21.0], [5000.0, 21.0], [5200.0, 7.0], [5300.0, 2.0], [5400.0, 1.0], [5600.0, 12.0], [5500.0, 6.0], [5700.0, 16.0], [5800.0, 6.0], [5900.0, 2.0], [6500.0, 1.0], [6800.0, 4.0], [6700.0, 7.0], [100.0, 26551.0], [200.0, 8972.0], [300.0, 4096.0], [400.0, 2184.0], [500.0, 1481.0]], "isOverall": false, "label": "get_network", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 100, "maxX": 6800.0, "title": "Response Time Distribution"}},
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
        data: {"result": {"minY": 810.0, "minX": 0.0, "ticks": [[0, "Requests having \nresponse time <= 500ms"], [1, "Requests having \nresponse time > 500ms and <= 1,500ms"], [2, "Requests having \nresponse time > 1,500ms"], [3, "Requests in error"]], "maxY": 177419.0, "series": [{"data": [[0.0, 177419.0]], "color": "#9ACD32", "isOverall": false, "label": "Requests having \nresponse time <= 500ms", "isController": false}, {"data": [[1.0, 4551.0]], "color": "yellow", "isOverall": false, "label": "Requests having \nresponse time > 500ms and <= 1,500ms", "isController": false}, {"data": [[2.0, 810.0]], "color": "orange", "isOverall": false, "label": "Requests having \nresponse time > 1,500ms", "isController": false}, {"data": [[3.0, 1866.0]], "color": "#FF6347", "isOverall": false, "label": "Requests in error", "isController": false}], "supportsControllersDiscrimination": false, "maxX": 3.0, "title": "Synthetic Response Times Distribution"}},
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
        data: {"result": {"minY": 47.15959613851748, "minX": 1.76757816E12, "maxY": 193.7535741158763, "series": [{"data": [[1.76757846E12, 49.91250147006942], [1.76757828E12, 193.7535741158763], [1.7675784E12, 50.0], [1.76757822E12, 50.0], [1.76757816E12, 47.15959613851748], [1.76757834E12, 96.2211042162041]], "isOverall": false, "label": "성능테스트", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.76757846E12, "title": "Active Threads Over Time"}},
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
        data: {"result": {"minY": 38.0, "minX": 1.0, "maxY": 1583.125, "series": [{"data": [[2.0, 387.0], [3.0, 221.0], [4.0, 493.5], [5.0, 506.0], [6.0, 493.0], [7.0, 471.2], [8.0, 123.375], [9.0, 484.0], [10.0, 140.33333333333334], [11.0, 344.0], [12.0, 67.0], [13.0, 337.4], [14.0, 73.33333333333333], [15.0, 543.6666666666666], [16.0, 630.0], [17.0, 77.0], [18.0, 317.5], [19.0, 305.5], [20.0, 1193.0], [21.0, 1583.125], [22.0, 171.57894736842098], [23.0, 270.7142857142857], [24.0, 80.68518518518515], [25.0, 152.34920634920633], [26.0, 109.44705882352942], [27.0, 80.57333333333332], [28.0, 66.40506329113924], [29.0, 120.50833333333337], [30.0, 150.79611650485433], [31.0, 88.74863387978145], [32.0, 82.48591549295776], [33.0, 90.91150442477877], [34.0, 70.87499999999999], [35.0, 88.41111111111114], [36.0, 69.86206896551721], [37.0, 74.30769230769234], [38.0, 71.4529411764706], [39.0, 122.61956521739131], [40.0, 93.41610738255031], [41.0, 77.24723247232473], [42.0, 89.93975903614461], [43.0, 80.30215827338127], [44.0, 104.43478260869564], [45.0, 86.7100591715976], [46.0, 87.61068702290079], [47.0, 78.97727272727273], [48.0, 74.81040892193303], [49.0, 117.44943820224721], [50.0, 85.08513522724881], [51.0, 469.0], [54.0, 525.6666666666666], [56.0, 875.0], [58.0, 778.0], [60.0, 945.5], [62.0, 987.5], [66.0, 550.0], [65.0, 561.0], [64.0, 937.0], [70.0, 790.0], [69.0, 1055.0], [74.0, 895.0], [79.0, 45.0], [78.0, 578.0], [77.0, 48.0], [76.0, 552.0], [82.0, 626.0], [81.0, 56.0], [80.0, 58.0], [87.0, 411.0], [89.0, 226.5], [95.0, 616.0], [94.0, 434.0], [99.0, 235.5], [102.0, 185.5], [101.0, 353.0], [100.0, 291.0], [107.0, 515.2], [105.0, 477.25], [109.0, 38.0], [108.0, 813.0], [114.0, 909.0], [112.0, 305.4], [117.0, 882.25], [123.0, 907.0], [121.0, 705.8], [127.0, 562.8333333333334], [135.0, 47.0], [134.0, 683.2], [130.0, 503.0], [129.0, 112.8], [128.0, 618.0], [143.0, 278.6666666666667], [142.0, 53.75], [140.0, 540.0], [139.0, 147.66666666666669], [138.0, 370.3333333333333], [137.0, 40.0], [136.0, 45.0], [151.0, 664.2], [150.0, 55.22222222222222], [149.0, 570.3333333333334], [147.0, 168.75], [146.0, 53.5], [144.0, 866.0], [159.0, 241.66666666666669], [158.0, 256.40000000000003], [157.0, 186.0], [156.0, 395.5], [155.0, 371.25], [154.0, 82.0], [153.0, 324.2857142857143], [166.0, 112.3125], [165.0, 50.0], [164.0, 107.0], [163.0, 57.0], [162.0, 47.285714285714285], [161.0, 86.5], [160.0, 448.0], [175.0, 189.57142857142856], [172.0, 53.0], [171.0, 114.2], [170.0, 364.66666666666663], [169.0, 487.5], [168.0, 97.55555555555556], [183.0, 90.75], [182.0, 77.83333333333333], [181.0, 52.0], [180.0, 65.33333333333333], [179.0, 89.33333333333333], [178.0, 74.71428571428571], [177.0, 273.75], [191.0, 130.33333333333334], [189.0, 113.77777777777777], [188.0, 65.83333333333333], [187.0, 83.2], [186.0, 97.42857142857142], [185.0, 71.5], [184.0, 82.5], [198.0, 106.42857142857143], [196.0, 121.60000000000001], [195.0, 84.75], [194.0, 87.15384615384616], [193.0, 111.75], [192.0, 231.28571428571428], [200.0, 235.10156844204064], [1.0, 454.66666666666663]], "isOverall": false, "label": "get_network", "isController": false}, {"data": [[89.49194675216361, 125.44396845856339]], "isOverall": false, "label": "get_network-Aggregated", "isController": false}], "supportsControllersDiscrimination": true, "maxX": 200.0, "title": "Time VS Threads"}},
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
        data : {"result": {"minY": 79584.3, "minX": 1.76757816E12, "maxY": 1461158.5, "series": [{"data": [[1.76757846E12, 500960.93333333335], [1.76757828E12, 1461002.3666666667], [1.7675784E12, 1269983.9333333333], [1.76757822E12, 1461158.5], [1.76757816E12, 413981.1666666667], [1.76757834E12, 1264667.6833333333]], "isOverall": false, "label": "Bytes received per second", "isController": false}, {"data": [[1.76757846E12, 119867.48333333334], [1.76757828E12, 281024.4166666667], [1.7675784E12, 296953.75], [1.76757822E12, 280974.3333333333], [1.76757816E12, 79584.3], [1.76757834E12, 243077.61666666667]], "isOverall": false, "label": "Bytes sent per second", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.76757846E12, "title": "Bytes Throughput Over Time"}},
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
        data: {"result": {"minY": 66.90532753145942, "minX": 1.76757816E12, "maxY": 231.68036117381502, "series": [{"data": [[1.76757846E12, 66.90532753145942], [1.76757828E12, 231.68036117381502], [1.7675784E12, 71.04884880132857], [1.76757822E12, 75.07287459548873], [1.76757816E12, 228.93525817022373], [1.76757834E12, 122.2818825030433]], "isOverall": false, "label": "get_network", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.76757846E12, "title": "Response Time Over Time"}},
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
        data: {"result": {"minY": 66.90044690109333, "minX": 1.76757816E12, "maxY": 231.1586405818927, "series": [{"data": [[1.76757846E12, 66.90044690109333], [1.76757828E12, 231.1586405818927], [1.7675784E12, 71.04293852361708], [1.76757822E12, 75.06562476481966], [1.76757816E12, 228.89230360464046], [1.76757834E12, 122.26245432929295]], "isOverall": false, "label": "get_network", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.76757846E12, "title": "Latencies Over Time"}},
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
        data: {"result": {"minY": 0.0, "minX": 1.76757816E12, "maxY": 24.118008527714707, "series": [{"data": [[1.76757846E12, 0.0], [1.76757828E12, 24.118008527714707], [1.7675784E12, 0.06491811061001673], [1.76757822E12, 0.043599327697363396], [1.76757816E12, 3.731024709945987], [1.76757834E12, 0.8994954474279292]], "isOverall": false, "label": "get_network", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.76757846E12, "title": "Connect Time Over Time"}},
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
        data: {"result": {"minY": 28.0, "minX": 1.76757816E12, "maxY": 6883.0, "series": [{"data": [[1.76757846E12, 517.0], [1.76757828E12, 6883.0], [1.7675784E12, 544.0], [1.76757822E12, 1277.0], [1.76757816E12, 6553.0], [1.76757834E12, 2318.0]], "isOverall": false, "label": "Max", "isController": false}, {"data": [[1.76757846E12, 32.0], [1.76757828E12, 32.0], [1.7675784E12, 32.0], [1.76757822E12, 28.0], [1.76757816E12, 29.0], [1.76757834E12, 34.0]], "isOverall": false, "label": "Min", "isController": false}, {"data": [[1.76757846E12, 85.0], [1.76757828E12, 417.0], [1.7675784E12, 91.0], [1.76757822E12, 93.0], [1.76757816E12, 520.8999999999996], [1.76757834E12, 86.0]], "isOverall": false, "label": "90th percentile", "isController": false}, {"data": [[1.76757846E12, 119.0], [1.76757828E12, 1063.9900000000016], [1.7675784E12, 213.0], [1.76757822E12, 350.0], [1.76757816E12, 2517.350000000002], [1.76757834E12, 199.950000000008]], "isOverall": false, "label": "99th percentile", "isController": false}, {"data": [[1.76757846E12, 64.0], [1.76757828E12, 172.0], [1.7675784E12, 66.0], [1.76757822E12, 63.0], [1.76757816E12, 89.0], [1.76757834E12, 67.0]], "isOverall": false, "label": "Median", "isController": false}, {"data": [[1.76757846E12, 94.0], [1.76757828E12, 589.9500000000007], [1.7675784E12, 102.0], [1.76757822E12, 109.0], [1.76757816E12, 1007.8999999999978], [1.76757834E12, 95.0]], "isOverall": false, "label": "95th percentile", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.76757846E12, "title": "Response Time Percentiles Over Time (successful requests only)"}},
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
    data: {"result": {"minY": 25.0, "minX": 17.0, "maxY": 3246.0, "series": [{"data": [[17.0, 1868.0], [21.0, 1995.0], [23.0, 1620.0], [24.0, 1360.5], [25.0, 2118.0], [29.0, 1465.5], [33.0, 1248.5], [35.0, 1144.0], [37.0, 678.0], [36.0, 1012.0], [44.0, 1046.5], [47.0, 704.0], [51.0, 946.0], [53.0, 910.0], [54.0, 472.5], [64.0, 542.5], [66.0, 209.0], [82.0, 126.0], [87.0, 140.0], [88.0, 576.5], [109.0, 265.0], [115.0, 112.0], [126.0, 157.0], [131.0, 133.0], [141.0, 80.0], [157.0, 79.0], [163.0, 181.0], [182.0, 60.0], [298.0, 145.0], [303.0, 69.0], [304.0, 92.0], [322.0, 71.5], [323.0, 95.5], [351.0, 67.0], [341.0, 62.0], [363.0, 105.5], [359.0, 60.0], [397.0, 80.5], [385.0, 52.0], [413.0, 65.5], [410.0, 102.0], [425.0, 66.5], [419.0, 58.0], [432.0, 75.0], [435.0, 106.0], [456.0, 65.0], [458.0, 66.0], [451.0, 63.0], [462.0, 86.0], [468.0, 83.5], [465.0, 103.0], [469.0, 72.0], [489.0, 82.0], [488.0, 102.0], [481.0, 77.0], [494.0, 58.0], [510.0, 71.0], [509.0, 85.0], [514.0, 78.0], [535.0, 67.0], [537.0, 74.0], [538.0, 75.0], [547.0, 83.0], [568.0, 63.0], [564.0, 179.5], [554.0, 270.5], [546.0, 72.0], [553.0, 67.0], [560.0, 76.0], [601.0, 66.0], [592.0, 68.0], [591.0, 62.0], [596.0, 56.0], [600.0, 63.0], [577.0, 83.0], [605.0, 191.0], [602.0, 73.0], [585.0, 64.0], [611.0, 65.0], [637.0, 67.0], [630.0, 187.0], [610.0, 71.0], [614.0, 69.0], [626.0, 72.0], [664.0, 66.0], [651.0, 59.0], [653.0, 66.0], [659.0, 62.0], [662.0, 68.0], [661.0, 69.0], [660.0, 66.0], [650.0, 65.0], [658.0, 64.0], [649.0, 64.0], [654.0, 59.0], [647.0, 61.0], [669.0, 71.0], [670.0, 68.0], [703.0, 64.0], [685.0, 65.0], [688.0, 63.0], [690.0, 68.0], [689.0, 69.0], [680.0, 64.0], [683.0, 67.0], [681.0, 67.5], [687.0, 66.0], [674.0, 68.0], [691.0, 72.0], [692.0, 63.0], [693.0, 69.0], [694.0, 66.0], [677.0, 73.0], [678.0, 66.0], [679.0, 64.0], [702.0, 68.0], [699.0, 71.0], [697.0, 67.0], [706.0, 67.0], [727.0, 65.0], [726.0, 67.0], [724.0, 68.0], [725.0, 69.0], [720.0, 67.0], [721.0, 64.0], [735.0, 63.0], [723.0, 67.0], [713.0, 65.0], [714.0, 68.0], [734.0, 69.0], [728.0, 63.0], [711.0, 66.0], [732.0, 82.0], [733.0, 67.0], [730.0, 66.0], [729.0, 67.0], [708.0, 66.0], [707.0, 73.0], [715.0, 65.0], [718.0, 65.0], [719.0, 67.0], [717.0, 68.0], [716.0, 62.0], [705.0, 66.0], [704.0, 251.0], [712.0, 68.0], [761.0, 102.0], [738.0, 62.0], [751.0, 66.0], [750.0, 64.0], [737.0, 66.0], [739.0, 66.0], [743.0, 66.0], [742.0, 67.0], [740.0, 67.0], [741.0, 63.0], [753.0, 63.0], [757.0, 65.0], [759.0, 105.0], [763.0, 61.0], [762.0, 64.0], [752.0, 65.0], [749.0, 71.0], [745.0, 66.0], [748.0, 64.0], [747.0, 63.0], [744.0, 65.0], [754.0, 61.0], [767.0, 61.0], [781.0, 59.0], [793.0, 61.0], [795.0, 60.0], [787.0, 61.0], [776.0, 61.0], [768.0, 61.0], [775.0, 62.0], [780.0, 64.0], [778.0, 61.0], [777.0, 62.0], [773.0, 64.0], [819.0, 218.0], [831.0, 227.0], [829.0, 228.0], [828.0, 171.0], [846.0, 199.0], [885.0, 94.0], [904.0, 219.0], [902.0, 197.0], [897.0, 194.0], [933.0, 106.0], [936.0, 85.0], [938.0, 118.0], [970.0, 90.0], [967.0, 184.0], [990.0, 108.0], [972.0, 128.0], [1008.0, 158.0], [1002.0, 198.0], [1017.0, 168.0], [998.0, 189.0], [1073.0, 131.0], [1040.0, 103.0], [1070.0, 119.0], [1041.0, 134.0], [1026.0, 137.0], [1077.0, 108.0], [1084.0, 140.0], [1062.0, 106.0], [1045.0, 188.0], [1064.0, 103.0], [1065.0, 129.0], [1137.0, 127.0], [1121.0, 115.0], [1098.0, 137.0], [1133.0, 120.0], [1163.0, 147.0], [1226.0, 106.0]], "isOverall": false, "label": "Successes", "isController": false}, {"data": [[29.0, 741.5], [33.0, 286.0], [36.0, 3246.0], [66.0, 84.5], [82.0, 104.0], [109.0, 65.0], [131.0, 66.5], [141.0, 1174.0], [157.0, 149.0], [163.0, 106.5], [298.0, 96.0], [303.0, 37.5], [304.0, 38.5], [322.0, 47.0], [323.0, 30.0], [351.0, 38.0], [341.0, 34.0], [363.0, 32.0], [359.0, 105.0], [397.0, 112.0], [413.0, 31.0], [410.0, 60.0], [425.0, 47.0], [419.0, 25.0], [432.0, 31.5], [435.0, 72.0], [456.0, 44.0], [458.0, 125.0], [451.0, 51.0], [462.0, 2431.0], [468.0, 70.0], [465.0, 54.0], [469.0, 56.0], [489.0, 61.0], [488.0, 64.5], [481.0, 37.0], [494.0, 36.0], [510.0, 35.0], [509.0, 38.0], [514.0, 43.0], [535.0, 32.5], [537.0, 41.5], [538.0, 38.0], [547.0, 89.0], [568.0, 48.0], [564.0, 280.5], [554.0, 130.5], [546.0, 38.0], [553.0, 37.0], [560.0, 44.5], [601.0, 45.0], [592.0, 33.0], [591.0, 32.0], [596.0, 43.0], [600.0, 28.0], [577.0, 41.5], [605.0, 100.5], [602.0, 42.5], [585.0, 39.0], [611.0, 26.0], [637.0, 37.5], [630.0, 83.5], [610.0, 41.0], [614.0, 41.0], [626.0, 31.0], [664.0, 39.0], [651.0, 29.0], [653.0, 32.5], [659.0, 36.0], [662.0, 47.0], [661.0, 33.0], [660.0, 40.0], [650.0, 35.0], [658.0, 39.0], [649.0, 38.0], [654.0, 25.0], [647.0, 35.0], [669.0, 47.5], [670.0, 47.0], [703.0, 36.5], [685.0, 28.0], [688.0, 29.0], [690.0, 40.0], [689.0, 45.5], [680.0, 41.0], [683.0, 40.0], [681.0, 39.0], [687.0, 38.5], [674.0, 32.0], [691.0, 40.5], [692.0, 38.0], [693.0, 35.0], [694.0, 42.0], [677.0, 42.0], [678.0, 41.0], [679.0, 38.0], [702.0, 45.0], [699.0, 32.0], [697.0, 40.5], [706.0, 33.0], [727.0, 39.0], [726.0, 39.0], [724.0, 40.0], [725.0, 31.0], [720.0, 43.0], [721.0, 28.0], [735.0, 32.5], [723.0, 40.5], [713.0, 31.0], [714.0, 39.0], [734.0, 38.0], [728.0, 36.0], [711.0, 42.0], [732.0, 41.0], [733.0, 40.0], [730.0, 43.0], [729.0, 35.0], [708.0, 44.0], [707.0, 42.5], [715.0, 40.0], [718.0, 33.5], [719.0, 38.0], [717.0, 33.5], [716.0, 43.0], [705.0, 38.0], [704.0, 113.0], [712.0, 31.5], [761.0, 63.0], [738.0, 31.0], [751.0, 34.0], [750.0, 38.0], [737.0, 38.5], [739.0, 38.0], [743.0, 38.0], [742.0, 46.0], [740.0, 42.0], [741.0, 33.0], [753.0, 39.5], [757.0, 33.5], [759.0, 84.5], [763.0, 33.0], [762.0, 38.0], [752.0, 40.5], [749.0, 34.0], [745.0, 41.0], [748.0, 42.0], [747.0, 38.5], [744.0, 41.0], [754.0, 30.5], [767.0, 35.5], [781.0, 30.0], [793.0, 32.5], [795.0, 39.0], [787.0, 39.0], [776.0, 31.0], [768.0, 42.0], [775.0, 33.0], [780.0, 34.0], [778.0, 37.0], [777.0, 35.0], [773.0, 36.5], [819.0, 125.5], [831.0, 82.0], [829.0, 93.5], [828.0, 111.5], [846.0, 94.0], [885.0, 224.5], [904.0, 85.5], [902.0, 110.5], [897.0, 110.5], [933.0, 44.0], [936.0, 44.5], [938.0, 74.5], [970.0, 39.0], [967.0, 108.5], [990.0, 81.5], [972.0, 53.0], [1008.0, 65.0], [1002.0, 91.0], [1017.0, 70.0], [998.0, 105.0], [1073.0, 80.0], [1040.0, 67.0], [1070.0, 44.0], [1041.0, 74.0], [1026.0, 64.5], [1077.0, 74.0], [1084.0, 71.0], [1062.0, 116.0], [1045.0, 125.5], [1064.0, 50.0], [1065.0, 75.0], [1137.0, 70.0], [1121.0, 55.5], [1098.0, 73.5], [1133.0, 139.5], [1163.0, 57.0], [1226.0, 91.0]], "isOverall": false, "label": "Failures", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 1000, "maxX": 1226.0, "title": "Response Time Vs Request"}},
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
    data: {"result": {"minY": 25.0, "minX": 17.0, "maxY": 3246.0, "series": [{"data": [[17.0, 1868.0], [21.0, 1995.0], [23.0, 1620.0], [24.0, 1360.5], [25.0, 2118.0], [29.0, 1465.5], [33.0, 1248.5], [35.0, 1144.0], [37.0, 678.0], [36.0, 1012.0], [44.0, 1046.5], [47.0, 704.0], [51.0, 946.0], [53.0, 910.0], [54.0, 472.5], [64.0, 542.5], [66.0, 209.0], [82.0, 126.0], [87.0, 140.0], [88.0, 576.5], [109.0, 265.0], [115.0, 112.0], [126.0, 157.0], [131.0, 133.0], [141.0, 80.0], [157.0, 78.5], [163.0, 181.0], [182.0, 60.0], [298.0, 145.0], [303.0, 69.0], [304.0, 92.0], [322.0, 71.5], [323.0, 95.5], [351.0, 67.0], [341.0, 62.0], [363.0, 105.5], [359.0, 60.0], [397.0, 80.5], [385.0, 52.0], [413.0, 65.5], [410.0, 102.0], [425.0, 66.5], [419.0, 58.0], [432.0, 75.0], [435.0, 106.0], [456.0, 65.0], [458.0, 66.0], [451.0, 63.0], [462.0, 86.0], [468.0, 83.5], [465.0, 103.0], [469.0, 72.0], [489.0, 82.0], [488.0, 102.0], [481.0, 77.0], [494.0, 58.0], [510.0, 71.0], [509.0, 85.0], [514.0, 78.0], [535.0, 67.0], [537.0, 74.0], [538.0, 75.0], [547.0, 83.0], [568.0, 63.0], [564.0, 179.5], [554.0, 270.5], [546.0, 72.0], [553.0, 67.0], [560.0, 76.0], [601.0, 66.0], [592.0, 68.0], [591.0, 62.0], [596.0, 56.0], [600.0, 63.0], [577.0, 83.0], [605.0, 191.0], [602.0, 73.0], [585.0, 64.0], [611.0, 65.0], [637.0, 67.0], [630.0, 187.0], [610.0, 71.0], [614.0, 69.0], [626.0, 72.0], [664.0, 66.0], [651.0, 59.0], [653.0, 66.0], [659.0, 62.0], [662.0, 68.0], [661.0, 69.0], [660.0, 66.0], [650.0, 65.0], [658.0, 64.0], [649.0, 64.0], [654.0, 59.0], [647.0, 61.0], [669.0, 71.0], [670.0, 68.0], [703.0, 64.0], [685.0, 65.0], [688.0, 63.0], [690.0, 68.0], [689.0, 69.0], [680.0, 64.0], [683.0, 67.0], [681.0, 67.5], [687.0, 66.0], [674.0, 68.0], [691.0, 72.0], [692.0, 63.0], [693.0, 69.0], [694.0, 66.0], [677.0, 73.0], [678.0, 66.0], [679.0, 64.0], [702.0, 68.0], [699.0, 71.0], [697.0, 67.0], [706.0, 67.0], [727.0, 65.0], [726.0, 67.0], [724.0, 68.0], [725.0, 69.0], [720.0, 67.0], [721.0, 64.0], [735.0, 63.0], [723.0, 67.0], [713.0, 65.0], [714.0, 68.0], [734.0, 69.0], [728.0, 63.0], [711.0, 66.0], [732.0, 82.0], [733.0, 67.0], [730.0, 66.0], [729.0, 67.0], [708.0, 66.0], [707.0, 73.0], [715.0, 65.0], [718.0, 65.0], [719.0, 67.0], [717.0, 68.0], [716.0, 62.0], [705.0, 66.0], [704.0, 251.0], [712.0, 68.0], [761.0, 102.0], [738.0, 62.0], [751.0, 66.0], [750.0, 64.0], [737.0, 66.0], [739.0, 66.0], [743.0, 66.0], [742.0, 67.0], [740.0, 67.0], [741.0, 63.0], [753.0, 63.0], [757.0, 65.0], [759.0, 105.0], [763.0, 61.0], [762.0, 64.0], [752.0, 65.0], [749.0, 71.0], [745.0, 66.0], [748.0, 64.0], [747.0, 63.0], [744.0, 65.0], [754.0, 61.0], [767.0, 61.0], [781.0, 59.0], [793.0, 61.0], [795.0, 60.0], [787.0, 61.0], [776.0, 61.0], [768.0, 61.0], [775.0, 62.0], [780.0, 64.0], [778.0, 61.0], [777.0, 62.0], [773.0, 64.0], [819.0, 218.0], [831.0, 227.0], [829.0, 228.0], [828.0, 171.0], [846.0, 199.0], [885.0, 94.0], [904.0, 219.0], [902.0, 197.0], [897.0, 194.0], [933.0, 106.0], [936.0, 85.0], [938.0, 118.0], [970.0, 90.0], [967.0, 184.0], [990.0, 108.0], [972.0, 128.0], [1008.0, 158.0], [1002.0, 198.0], [1017.0, 168.0], [998.0, 189.0], [1073.0, 131.0], [1040.0, 103.0], [1070.0, 119.0], [1041.0, 134.0], [1026.0, 137.0], [1077.0, 108.0], [1084.0, 140.0], [1062.0, 106.0], [1045.0, 188.0], [1064.0, 103.0], [1065.0, 129.0], [1137.0, 127.0], [1121.0, 115.0], [1098.0, 137.0], [1133.0, 120.0], [1163.0, 147.0], [1226.0, 106.0]], "isOverall": false, "label": "Successes", "isController": false}, {"data": [[29.0, 741.5], [33.0, 286.0], [36.0, 3246.0], [66.0, 84.5], [82.0, 104.0], [109.0, 65.0], [131.0, 66.5], [141.0, 1170.5], [157.0, 149.0], [163.0, 106.5], [298.0, 95.5], [303.0, 37.5], [304.0, 38.5], [322.0, 47.0], [323.0, 30.0], [351.0, 38.0], [341.0, 34.0], [363.0, 32.0], [359.0, 105.0], [397.0, 112.0], [413.0, 31.0], [410.0, 60.0], [425.0, 47.0], [419.0, 25.0], [432.0, 31.5], [435.0, 72.0], [456.0, 44.0], [458.0, 125.0], [451.0, 51.0], [462.0, 2409.5], [468.0, 70.0], [465.0, 54.0], [469.0, 56.0], [489.0, 61.0], [488.0, 64.5], [481.0, 37.0], [494.0, 36.0], [510.0, 35.0], [509.0, 38.0], [514.0, 43.0], [535.0, 32.5], [537.0, 41.5], [538.0, 38.0], [547.0, 89.0], [568.0, 48.0], [564.0, 280.5], [554.0, 130.5], [546.0, 38.0], [553.0, 37.0], [560.0, 44.5], [601.0, 45.0], [592.0, 33.0], [591.0, 32.0], [596.0, 43.0], [600.0, 28.0], [577.0, 41.5], [605.0, 100.5], [602.0, 42.5], [585.0, 39.0], [611.0, 26.0], [637.0, 37.5], [630.0, 83.5], [610.0, 40.0], [614.0, 41.0], [626.0, 31.0], [664.0, 39.0], [651.0, 29.0], [653.0, 32.0], [659.0, 36.0], [662.0, 47.0], [661.0, 33.0], [660.0, 40.0], [650.0, 35.0], [658.0, 39.0], [649.0, 38.0], [654.0, 25.0], [647.0, 35.0], [669.0, 47.5], [670.0, 47.0], [703.0, 36.5], [685.0, 28.0], [688.0, 29.0], [690.0, 40.0], [689.0, 45.5], [680.0, 41.0], [683.0, 40.0], [681.0, 39.0], [687.0, 38.5], [674.0, 32.0], [691.0, 40.5], [692.0, 38.0], [693.0, 35.0], [694.0, 42.0], [677.0, 42.0], [678.0, 41.0], [679.0, 38.0], [702.0, 45.0], [699.0, 32.0], [697.0, 40.5], [706.0, 33.0], [727.0, 39.0], [726.0, 39.0], [724.0, 40.0], [725.0, 31.0], [720.0, 43.0], [721.0, 28.0], [735.0, 32.5], [723.0, 40.5], [713.0, 31.0], [714.0, 39.0], [734.0, 38.0], [728.0, 36.0], [711.0, 42.0], [732.0, 41.0], [733.0, 40.0], [730.0, 43.0], [729.0, 35.0], [708.0, 44.0], [707.0, 42.5], [715.0, 40.0], [718.0, 33.5], [719.0, 38.0], [717.0, 33.5], [716.0, 43.0], [705.0, 38.0], [704.0, 113.0], [712.0, 31.5], [761.0, 63.0], [738.0, 31.0], [751.0, 34.0], [750.0, 38.0], [737.0, 38.5], [739.0, 38.0], [743.0, 38.0], [742.0, 46.0], [740.0, 42.0], [741.0, 33.0], [753.0, 39.5], [757.0, 33.5], [759.0, 84.5], [763.0, 33.0], [762.0, 38.0], [752.0, 40.5], [749.0, 34.0], [745.0, 41.0], [748.0, 42.0], [747.0, 38.5], [744.0, 41.0], [754.0, 30.5], [767.0, 35.5], [781.0, 30.0], [793.0, 32.5], [795.0, 39.0], [787.0, 39.0], [776.0, 31.0], [768.0, 42.0], [775.0, 33.0], [780.0, 34.0], [778.0, 37.0], [777.0, 35.0], [773.0, 36.5], [819.0, 125.5], [831.0, 82.0], [829.0, 93.5], [828.0, 111.0], [846.0, 94.0], [885.0, 224.5], [904.0, 85.5], [902.0, 110.5], [897.0, 110.5], [933.0, 44.0], [936.0, 44.5], [938.0, 74.5], [970.0, 39.0], [967.0, 108.5], [990.0, 81.5], [972.0, 53.0], [1008.0, 65.0], [1002.0, 91.0], [1017.0, 70.0], [998.0, 105.0], [1073.0, 80.0], [1040.0, 67.0], [1070.0, 44.0], [1041.0, 74.0], [1026.0, 64.5], [1077.0, 74.0], [1084.0, 71.0], [1062.0, 116.0], [1045.0, 125.5], [1064.0, 50.0], [1065.0, 75.0], [1137.0, 70.0], [1121.0, 55.5], [1098.0, 73.5], [1133.0, 139.5], [1163.0, 57.0], [1226.0, 91.0]], "isOverall": false, "label": "Failures", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 1000, "maxX": 1226.0, "title": "Latencies Vs Request"}},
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
        data: {"result": {"minY": 189.01666666666668, "minX": 1.76757816E12, "maxY": 702.1666666666666, "series": [{"data": [[1.76757846E12, 282.6], [1.76757828E12, 667.0], [1.7675784E12, 702.1666666666666], [1.76757822E12, 664.3833333333333], [1.76757816E12, 189.01666666666668], [1.76757834E12, 572.2666666666667]], "isOverall": false, "label": "hitsPerSecond", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.76757846E12, "title": "Hits Per Second"}},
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
        data: {"result": {"minY": 1.6833333333333333, "minX": 1.76757816E12, "maxY": 694.7833333333333, "series": [{"data": [[1.76757846E12, 280.15], [1.76757828E12, 657.9], [1.7675784E12, 694.7833333333333], [1.76757822E12, 658.0333333333333], [1.76757816E12, 186.5], [1.76757834E12, 568.9666666666667]], "isOverall": false, "label": "200", "isController": false}, {"data": [[1.76757846E12, 3.283333333333333], [1.76757828E12, 6.6], [1.7675784E12, 7.383333333333334], [1.76757822E12, 6.35], [1.76757816E12, 1.6833333333333333], [1.76757834E12, 5.8]], "isOverall": false, "label": "422", "isController": false}], "supportsControllersDiscrimination": false, "granularity": 60000, "maxX": 1.76757846E12, "title": "Codes Per Second"}},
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
        data: {"result": {"minY": 1.6833333333333333, "minX": 1.76757816E12, "maxY": 694.7833333333333, "series": [{"data": [[1.76757846E12, 280.15], [1.76757828E12, 657.9], [1.7675784E12, 694.7833333333333], [1.76757822E12, 658.0333333333333], [1.76757816E12, 186.5], [1.76757834E12, 568.9666666666667]], "isOverall": false, "label": "get_network-success", "isController": false}, {"data": [[1.76757846E12, 3.283333333333333], [1.76757828E12, 6.6], [1.7675784E12, 7.383333333333334], [1.76757822E12, 6.35], [1.76757816E12, 1.6833333333333333], [1.76757834E12, 5.8]], "isOverall": false, "label": "get_network-failure", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.76757846E12, "title": "Transactions Per Second"}},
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
        data: {"result": {"minY": 1.6833333333333333, "minX": 1.76757816E12, "maxY": 694.7833333333333, "series": [{"data": [[1.76757846E12, 280.15], [1.76757828E12, 657.9], [1.7675784E12, 694.7833333333333], [1.76757822E12, 658.0333333333333], [1.76757816E12, 186.5], [1.76757834E12, 568.9666666666667]], "isOverall": false, "label": "Transaction-success", "isController": false}, {"data": [[1.76757846E12, 3.283333333333333], [1.76757828E12, 6.6], [1.7675784E12, 7.383333333333334], [1.76757822E12, 6.35], [1.76757816E12, 1.6833333333333333], [1.76757834E12, 5.8]], "isOverall": false, "label": "Transaction-failure", "isController": false}], "supportsControllersDiscrimination": true, "granularity": 60000, "maxX": 1.76757846E12, "title": "Total Transactions Per Second"}},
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

