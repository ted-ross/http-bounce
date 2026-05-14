#
# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License
#

import os
import falcon
import json

class Endpoint(object):
    '''
    '''
    def __init__(self, my_host):
        self.my_host = my_host

    def on_get(self, req, res):
        '''
        '''
        try:
            index = req.get_param_as_int('id')
            result = {
                'status'    : 'success',
                'processor' : self.my_host,
                'id'        : index
            }
            res.text = json.dumps(result)
        except Exception as error:
            result = {
                'status' : 'error',
                'error'  : '%r' % error
            }
            res.text = json.dumps(result)


def main(api):
    hostname = os.getenv('HOSTNAME', 'unknown')
    endpoint = Endpoint(hostname)
    api.add_route('/api', endpoint)


api = falcon.API()
main(api)
