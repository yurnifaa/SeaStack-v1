// JavaScript library for live communication between the webpage and our Python script

let eel = {};
eel._host = window.location.origin;
eel._path = '/eel.js'; // This will be intercepted by Eel

(function () {
    let exposed_functions = [];
    let ws = null;
    let message_callbacks = {};
    let on_open_callback = () => {};
    let on_close_callback = () => {}; 
    let _log_error = console.error;

    eel.set_host = function (host) {
        eel._host = host;
    };

    eel.expose = function (f, name) {
        if (name === undefined) {
            name = f.name;
        }
        exposed_functions[name] = f;
    };

    eel._mock_print = function(s) {
        // Mock print for testing
    };

    eel._mock_call = function(name, args, callback) {
        // Mock call for testing
        if (callback) {
            setTimeout(() => callback(null), 100);
        }
    };

    eel._init = function () {
        on_open_callback = () => {
            console.log('Eel connection established');
        };

        on_close_callback = (event) => {
            console.error('Eel connection lost. Trying to reconnect...');
            setTimeout(eel._init, 1000); // Try to reconnect every second
        };

        let path = `${eel._host.replace('http', 'ws')}/eel`;
        ws = new WebSocket(path);
        ws.onopen = on_open_callback;
        ws.onclose = on_close_callback;
        ws.onmessage = (event) => {
            let message = JSON.parse(event.data);
            if (message.call) {
                // This is a call from Python
                let func = exposed_functions[message.call];
                let args = message.args || [];
                if (func) {
                    try {
                        let result = func(...args);
                        if (message.callback_id) {
                            ws.send(JSON.stringify({ return: message.callback_id, value: result }));
                        }
                    } catch (error) {
                        if (message.callback_id) {
                            ws.send(JSON.stringify({ return: message.callback_id, error: error.toString() }));
                        }
                    }
                }
            } else if (message.return) {
                // This is a return value from a Python call
                let callback = message_callbacks[message.return];
                if (callback) {
                    if (message.error) {
                        callback(message.error);
                    } else {
                        callback(message.value);
                    }
                    delete message_callbacks[message.return];
                }
            }
        };
    };

    // Helper to generate unique callback IDs
    function _generate_callback_id() {
        return (Math.random().toString(36) + '00000000000000000').slice(2, 10 + 2);
    }

    // Create proxy functions for all exposed Python functions
    eel._call = function (name, args) {
        return new Promise((resolve, reject) => {
            if (ws === null || ws.readyState !== WebSocket.OPEN) {
                return reject(new Error('Eel is not connected.'));
            }
            
            let callback_id = _generate_callback_id();
            message_callbacks[callback_id] = (value) => {
                if (value instanceof Error) {
                    reject(value);
                } else {
                    resolve(value);
                }
            };
            ws.send(JSON.stringify({ call: name, args: args, callback_id: callback_id }));
        });
    };

    // Initialize Eel
    if (window.eel) {
        on_open_callback = window.eel.on_open_callback;
        on_close_callback = window.eel.on_close_callback;
        ws = window.eel.ws;
    } else {
        eel._init();
    }
    
    // Proxy for Python functions
    eel = new Proxy(eel, {
        get(target, prop, receiver) {
            if (prop in target) {
                return Reflect.get(target, prop, receiver);
            }
            return (...args) => eel._call(prop, args);
        }
    });

    window.eel = eel;
})();