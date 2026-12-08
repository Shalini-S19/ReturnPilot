import { useParams } from "react-router-dom";

function ReturnDetails() {
  const { id } = useParams();
  return <h1>Return Details (ID: {id})</h1>;
}
export default ReturnDetails;