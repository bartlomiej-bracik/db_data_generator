
import './App.css'
import Button from '@mui/material/Button'
import ResponsiveAppBar from "./UpBar";
//import React from "react";

import TextField from '@mui/material/TextField'

import FormControlLabel from '@mui/material/FormControlLabel'
import Switch from '@mui/material/Switch'
import FormGroup from '@mui/material/FormGroup'
import Card from '@mui/material/Card';
import Box from '@mui/material/Box';
import  {Stack} from "@mui/material";



function App() {
 
  const submitToGenerator = async (e:React.FormEvent<HTMLFormElement>) => {
  e.preventDefault();

  const formData = new FormData(e.currentTarget);

  const data = {
    db_name: formData.get("db_name"),
    db_address: formData.get("db_address"),
    db_table_name: formData.get("db_table_name"),
    db_login: formData.get("db_login"),
    db_port: formData.get("db_port"),
    db_password: formData.get("db_password"),
    num_of_records: 10, 
    include_name: formData.has("sw_name"),
    include_email: formData.has("sw_email"),
    include_address: formData.has("sw_address"),
    include_phone_number: formData.has("sw_phone_num"),
    include_job: formData.has("sw_job"),
  };

  console.log(data);

  const response = await fetch("http://localhost:8000/generate/", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  });
  alert( JSON.stringify(data))
  const result = await response.json();

  console.log(result.message);
};

  return (
    <>
    <ResponsiveAppBar/>
    <h1>Generator tabel baz danych</h1>
    <Box 
    sx ={{
      display: 'flex',
      justifyContent: 'center', 
      alignItems: 'center'
    }}
    >
    <Card
      sx={{ 
      width: {
      xs: '100%',  // Na telefonach karta zajmie całą szerokość
      sm: 300,     // Od tabletów wzwyż będzie miała 300px
      md: 400      // Od komputerów wzwyż będzie miała 400px
 
    } }}
    >

      <form onSubmit={submitToGenerator}> <FormGroup >
      <Stack direction="column" spacing={2}>
      <TextField name="db_address" label="DB Addres" variant="standard" defaultValue="192.168.1.46" />
      <TextField name="db_port" label="DB Port" variant="standard" defaultValue="3306"/>
      <TextField name="db_name" label="DB Name" variant="standard" defaultValue="testowa_z_frontendu"/>
      <TextField name="db_table_name" label="Table Name" variant="standard" defaultValue="testowa_z_dockera"/>
      
      <TextField name="db_login" label="Table Name" variant="standard" defaultValue="app"/>
      <TextField name="db_password" label="Table Name" variant="standard" defaultValue="haslo123"/>
      </Stack>

      <FormControlLabel control={<Switch name="sw_name" defaultChecked />} label="Name" />
      <FormControlLabel control={<Switch name="sw_email" />} label="Email" />
      <FormControlLabel control={<Switch name="sw_address"/>} label="Address" />
      <FormControlLabel control={<Switch name="sw_phon_num"  />} label="Phone number" />
      <FormControlLabel control={<Switch name="sw_job" />} label="Job" />

       <Button variant="text" type="submit">Generuj </Button>

    </FormGroup> </form>
    
     
    

    </Card>
    
    </Box>


    </>
  )
}

export default App
